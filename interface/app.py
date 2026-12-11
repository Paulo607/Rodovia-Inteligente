from pathlib import Path
import json
import pandas as pd
import streamlit as st
import plotly.express as px
from PIL import Image

ROOT = Path(__file__).parent
DATA = ROOT / "dados"

st.set_page_config(
    page_title="Rodovia Inteligente | Sergipe",
    page_icon="🛣️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .block-container {padding-top: 1.6rem; padding-bottom: 2rem;}
    [data-testid="stMetric"] {background: #f5f7fb; padding: 14px 16px; border-radius: 12px; border: 1px solid #e7ebf2;}
    .small-note {font-size: 0.88rem; color: #64748b;}
    .hero {padding: 1.2rem 1.4rem; border-radius: 16px; background: linear-gradient(110deg,#102a43,#1d4e69); color:white; margin-bottom:1rem;}
    .hero p {color:#dbeafe; margin-bottom:0;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def read_csv(path):
    if not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_csv(path)
    except UnicodeDecodeError:
        return pd.read_csv(path, encoding="latin1")

@st.cache_data
def read_json(path):
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def fmt_num(value, digits=1):
    try:
        if pd.isna(value):
            return "—"
        return f"{float(value):,.{digits}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except Exception:
        return "—"

def pct(value):
    try:
        return f"{float(value)*100:.1f}%".replace(".", ",")
    except Exception:
        return "—"

def show_image(filename, caption=None):
    p = DATA / filename
    if p.exists():
        st.image(str(p), caption=caption, use_container_width=True)
    else:
        st.info(f"Imagem não encontrada: {filename}")

metrics = read_json(DATA / "metricas_checkin3.json")
dnit_summary = read_json(DATA / "integracao_dnit" / "resumo_integracao_dnit.json")
pav = read_csv(DATA / "integracao_dnit" / "pavimento_com_vmda_e_obras.csv")
priority = read_csv(DATA / "integracao_dnit" / "ordenacao_exploratoria_icm_vmda.csv")
works = read_csv(DATA / "integracao_dnit" / "obras_sergipe_mensal.csv")
detectors = read_csv(DATA / "comparacao_detectores.csv")
laudos = read_csv(DATA / "laudos.csv")
bias = read_csv(DATA / "vies_detector_por_grupo.csv")
visual_rank = read_csv(DATA / "ranking_trechos.csv")

with st.sidebar:
    st.markdown("## 🛣️ Rodovia Inteligente")
    st.caption("Sistema demonstrativo de análise e apoio à manutenção rodoviária")
    page = st.radio(
        "Navegação",
        ["Visão geral", "Pavimentação e tráfego", "Obras", "Visão computacional", "Clima e imagens", "Laudos e metodologia"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Projeto acadêmico • Sergipe")
    st.caption("Dados processados previamente no notebook. Esta interface não reexecuta o pipeline.")

st.markdown("""
<div class="hero">
  <h1 style="margin:0;">Rodovia Inteligente</h1>
  <p>Inteligência artificial e integração de dados para apoiar a análise e a priorização da manutenção rodoviária em Sergipe.</p>
</div>
""", unsafe_allow_html=True)

if page == "Visão geral":
    st.subheader("Painel geral")
    total = dnit_summary.get("registros_pavimento", len(pav))
    vmda = dnit_summary.get("registros_com_vmda", int(pav["VMDa"].notna().sum()) if "VMDa" in pav else 0)
    obras_n = dnit_summary.get("registros_obras_mensais_se", len(works))
    contracts = dnit_summary.get("contratos_distintos_se", works["Contrato"].nunique() if "Contrato" in works else 0)
    yolo = metrics.get("yolo", {})
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Registros de pavimentação", f"{total:,}".replace(",", "."))
    c2.metric("Associações com VMDa", f"{vmda:,}".replace(",", "."), f"{dnit_summary.get('percentual_com_vmda', 0):.2f}%".replace(".", ","))
    c3.metric("Registros mensais de obras", obras_n)
    c4.metric("Contratos distintos", contracts)
    st.markdown("### O que o protótipo reúne")
    a,b = st.columns(2)
    with a:
        st.markdown("**Dados de infraestrutura**")
        st.write("• Condição do pavimento pelo ICM")
        st.write("• Volume Médio Diário Anual (VMDa)")
        st.write("• Registros mensais de obras")
        st.write("• Dados climáticos obtidos pelo Open-Meteo")
    with b:
        st.markdown("**Experimentos de inteligência artificial**")
        st.write("• Comparação de quatro modelos YOLO e Roboflow")
        st.write("• Análise exploratória de viés e explicabilidade")
        st.write("• Geração de três laudos com Gemini")
    st.markdown("### Condição do pavimento por rodovia")
    show_image("fig_distribuicao_icm_dnit.png", "Distribuição dos registros por classe do ICM.")
    st.markdown("### Priorização exploratória")
    show_image("fig_top15_prioridade_dnit.png", "Ordenação exploratória que combina classe do ICM e VMDa.")
    st.info("O ranking é uma regra exploratória do projeto, não um protocolo oficial do DNIT. A interface apresenta resultados já calculados; não prevê automaticamente a deterioração futura.")

elif page == "Pavimentação e tráfego":
    st.subheader("Consulta de pavimentação e tráfego")
    if pav.empty:
        st.error("A base de pavimentação não foi encontrada.")
    else:
        df = pav.copy()
        road_options = ["Todas"] + sorted(df["rodovia"].dropna().astype(str).unique().tolist())
        r1,r2,r3 = st.columns(3)
        road = r1.selectbox("Rodovia", road_options)
        classes = ["Todas"] + sorted(df["classe_ICM"].dropna().astype(str).unique().tolist())
        icm_class = r2.selectbox("Classe do ICM", classes)
        direction_options = ["Todos"] + sorted(df["sentido"].dropna().astype(str).unique().tolist())
        direction = r3.selectbox("Sentido", direction_options)
        if road != "Todas": df = df[df["rodovia"].astype(str) == road]
        if icm_class != "Todas": df = df[df["classe_ICM"].astype(str) == icm_class]
        if direction != "Todos": df = df[df["sentido"].astype(str) == direction]
        st.caption(f"{len(df)} registros correspondem aos filtros selecionados.")
        k1,k2,k3 = st.columns(3)
        k1.metric("Registros exibidos", len(df))
        k2.metric("ICM médio", fmt_num(df["ICM"].mean(),2) if "ICM" in df else "—")
        k3.metric("VMDa médio", fmt_num(df["VMDa"].mean(),0) if "VMDa" in df else "—")
        if "classe_ICM" in df:
            counts = df.groupby(["rodovia","classe_ICM"], dropna=False).size().reset_index(name="Registros")
            fig = px.bar(counts, x="rodovia", y="Registros", color="classe_ICM", barmode="group",
                         title="Distribuição das classes ICM nos registros filtrados")
            st.plotly_chart(fig, use_container_width=True)
        cols = [c for c in ["rodovia","km","sentido","data_avaliacao","IP","IC","ICM","classe_ICM","VMDa","possui_obra_com_intervalo_sobreposto"] if c in df.columns]
        st.dataframe(df[cols], use_container_width=True, hide_index=True)
        st.download_button("Baixar consulta filtrada (CSV)", df.to_csv(index=False).encode("utf-8-sig"),
                           "consulta_pavimentacao.csv", "text/csv")
        st.markdown("### Ranking exploratório ICM + VMDa")
        if not priority.empty:
            top = priority.head(20).copy()
            cols2 = [c for c in ["ordem_prioridade_exploratoria","rodovia","km","sentido","classe_ICM","ICM","VMDa","possui_obra_com_intervalo_sobreposto"] if c in top.columns]
            st.dataframe(top[cols2], use_container_width=True, hide_index=True)
            st.caption("A ordenação prioriza primeiro a gravidade da classe ICM e, em seguida, considera o VMDa. É uma regra experimental definida no projeto.")

elif page == "Obras":
    st.subheader("Registros de obras em Sergipe")
    if works.empty:
        st.warning("A base mensal de obras não foi encontrada.")
    else:
        df = works.copy()
        if "mes_relatorio" in df:
            months = ["Todos"] + sorted(df["mes_relatorio"].dropna().unique().tolist())
            selected = st.selectbox("Mês do relatório", months)
            if selected != "Todos":
                df = df[df["mes_relatorio"] == selected]
        st.metric("Registros exibidos", len(df))
        show_cols = [c for c in ["mes_relatorio","BR","Contrato","Empresa","Objeto","Extensão (km)","Pavimentação (km)","Restauração (km)","Término Vigência Obra"] if c in df.columns]
        st.dataframe(df[show_cols], use_container_width=True, hide_index=True)
        st.download_button("Baixar registros exibidos (CSV)", df.to_csv(index=False).encode("utf-8-sig"),
                           "obras_sergipe.csv", "text/csv")
        st.warning("Os relatórios mensais podem repetir contratos. A presença de um registro não comprova, por si só, que a obra foi concluída ou que houve melhoria na condição do pavimento.")

elif page == "Visão computacional":
    st.subheader("Experimentos de detecção de defeitos")
    if detectors.empty:
        st.error("Arquivo de comparação dos detectores não encontrado.")
    else:
        d = detectors.copy()
        d["modelo_curto"] = d["detector"].astype(str).str.replace("ultralytics:", "", regex=False).str.replace("roboflow:", "Roboflow: ", regex=False)
        for col in ["precisao","recall","f1","ap50"]:
            if col in d: d[col+"_pct"] = d[col] * 100
        st.markdown("### Comparação dos detectores")
        chart = d.melt(id_vars="modelo_curto", value_vars=[c for c in ["precisao_pct","recall_pct","f1_pct","ap50_pct"] if c in d],
                       var_name="Métrica", value_name="Percentual")
        chart["Métrica"] = chart["Métrica"].str.replace("_pct","",regex=False).str.upper()
        fig = px.bar(chart, x="modelo_curto", y="Percentual", color="Métrica", barmode="group",
                     title="Métricas na avaliação disponível")
        fig.update_layout(xaxis_title="Detector", yaxis_title="Percentual (%)")
        st.plotly_chart(fig, use_container_width=True)
        show = d[["modelo_curto"] + [c for c in ["precisao","recall","f1","ap50","n_imagens","falhas"] if c in d]].copy()
        for c in ["precisao","recall","f1","ap50"]:
            if c in show: show[c] = show[c].map(lambda x: pct(x))
        st.dataframe(show, use_container_width=True, hide_index=True)
        st.markdown("### Resultado visual salvo no experimento")
        show_image("fig_comparacao_detectores.png", "Comparação original dos detectores.")
        x,y = st.columns(2)
        with x: show_image("fig_deteccao_exemplo.png", "Exemplo de detecção.")
        with y: show_image("fig_erros_detector.png", "Exemplo de erros do detector.")
        st.markdown("### Modelo selecionado no experimento")
        st.metric("Detector", metrics.get("yolo_detector_escolhido", yolo_name if (yolo_name := "—") else "—"))
        st.caption(f"Precisão: {pct(metrics.get('yolo',{}).get('precisao'))} • Recall: {pct(metrics.get('yolo',{}).get('recall'))} • F1: {pct(metrics.get('yolo',{}).get('f1'))} • AP50: {pct(metrics.get('yolo',{}).get('ap50'))}")
        st.warning("A avaliação utilizou 10 imagens de teste e 41 rótulos válidos. O critério de correspondência das caixas não diferenciou as classes; portanto, as métricas não comprovam a classificação correta de cada tipo de defeito.")
        st.info("Esta versão da interface consulta os resultados já produzidos. Os pesos dos modelos não estão incluídos no ZIP; por isso, a análise de novas imagens diretamente pela interface não está habilitada.")

elif page == "Clima e imagens":
    st.subheader("Dados climáticos e ranking visual demonstrativo")
    c1,c2 = st.columns(2)
    with c1: show_image("fig_clima_sazonal.png", "Resumo climático sazonal.")
    with c2: show_image("fig_chuva_exemplo.png", "Exemplo de análise de precipitação.")
    st.markdown("### Ranking visual dos trechos do experimento")
    if not visual_rank.empty:
        st.caption("Este ranking expressa a fração da imagem pública atribuída artificialmente ao trecho que foi ocupada por defeitos detectados. Não representa inspeção georreferenciada da rodovia.")
        if "frac_area_defeitos" in visual_rank:
            tmp = visual_rank.sort_values("frac_area_defeitos", ascending=False).head(20)
            fig = px.bar(tmp, x="trecho_id", y="frac_area_defeitos", color="rodovia",
                         title="Fração da imagem ocupada por defeitos (demonstrativo)")
            fig.update_layout(yaxis_title="Fração da imagem", xaxis_title="Trecho demonstrativo")
            st.plotly_chart(fig, use_container_width=True)
        st.dataframe(visual_rank[[c for c in ["trecho_id","rodovia","chuva_7d","chuva_30d","frac_area_defeitos","n_defeitos","tipo_indicador"] if c in visual_rank.columns]],
                     use_container_width=True, hide_index=True)
    st.warning("As imagens do experimento original foram atribuídas artificialmente aos trechos SE-050/SE-100. Não são fotografias georreferenciadas desses locais e não devem ser cruzadas diretamente com os registros DNIT da BR-101/BR-235.")

elif page == "Laudos e metodologia":
    st.subheader("Laudos técnicos gerados")
    if laudos.empty:
        st.info("Nenhum arquivo de laudos foi encontrado.")
    else:
        for i, row in laudos.iterrows():
            label = str(row.get("trecho_id", f"Laudo {i+1}"))
            with st.expander(label, expanded=(i == 0)):
                st.caption(f"Modelo: {row.get('modelo_gemini','não informado')} • Fonte: {row.get('fonte_laudo','não informada')}")
                st.write(row.get("laudo", "Texto do laudo indisponível."))
                if pd.notna(row.get("prompt")):
                    with st.popover("Ver prompt utilizado"):
                        st.text(str(row["prompt"]))
    st.markdown("### Limitações e cuidados de interpretação")
    notes = dnit_summary.get("observacoes", [])
    for note in notes:
        st.write("• " + str(note))
    st.write("• O modelo de risco de deterioração em 12 meses permanece desativado por falta de dados reais suficientes para treinamento.")
    st.write("• A análise de viés é exploratória, com amostras pequenas e intervalos de confiança amplos.")
    st.write("• Os dados climáticos não demonstram, isoladamente, relação causal com a condição do pavimento.")
    st.markdown("### Análise exploratória de viés")
    if not bias.empty:
        st.dataframe(bias, use_container_width=True, hide_index=True)
    else:
        show_image("fig_painel_ranking.png", "Painel de resultados do experimento original.")
    prompt_file = DATA / "prompts_utilizados.md"
    if prompt_file.exists():
        with st.expander("Consultar arquivo de prompts utilizados"):
            st.markdown(prompt_file.read_text(encoding="utf-8"))

st.divider()
st.caption("Rodovia Inteligente • Protótipo acadêmico de apoio à análise. As informações não substituem inspeção de campo nem avaliação técnica de engenharia.")
