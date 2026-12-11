# Rodovia Inteligente — Interface demonstrativa

Esta aplicação Streamlit apresenta os resultados já processados no notebook e exportados em `saida_checkin3_integrado_v7.zip`.

## O que a interface apresenta
- Painel geral com indicadores do DNIT.
- Consulta filtrável dos registros de pavimentação, ICM e VMDa.
- Ordenação exploratória ICM + VMDa.
- Registros mensais de obras.
- Comparação de detectores YOLO e Roboflow.
- Resultados climáticos e ranking visual demonstrativo.
- Laudos existentes do Gemini e limitações metodológicas.

## Importante
A interface **não executa novamente o notebook**, não treina modelos e não faz novas chamadas ao Gemini. Ela lê os arquivos que já foram gerados. Os pesos dos modelos YOLO não estão no ZIP de resultados; portanto, a detecção de novas imagens não está habilitada nesta versão.

As imagens atribuídas artificialmente aos trechos SE-050/SE-100 não são fotografias georreferenciadas dessas rodovias. O ranking ICM + VMDa é exploratório e não é um protocolo oficial do DNIT. O modelo de risco em 12 meses permanece desativado.

## Como executar no Windows (VS Code)

1. Extraia `Rodovia_Inteligente_Interface.zip` em uma pasta.
2. Abra essa pasta no VS Code.
3. Abra o terminal integrado (Terminal > Novo Terminal).
4. Crie um ambiente virtual:

   ```powershell
   py -m venv .venv
   ```

5. Ative o ambiente:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   Se o PowerShell bloquear a ativação, use:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .venv\Scripts\Activate.ps1
   ```

6. Instale as dependências:

   ```powershell
   py -m pip install -r requirements.txt
   ```

7. Inicie a interface:

   ```powershell
   py -m streamlit run app.py
   ```

8. O navegador abrirá a aplicação. Se não abrir automaticamente, acesse `http://localhost:8501`.

## Estrutura

```text
Rodovia_Inteligente_Interface/
├── app.py
├── requirements.txt
├── README.md
└── dados/
    ├── metricas_checkin3.json
    ├── comparacao_detectores.csv
    ├── laudos.csv
    ├── ranking_trechos.csv
    ├── imagens e logs
    └── integracao_dnit/
        ├── resultados_integracao_dnit.xlsx
        ├── pavimento_com_vmda_e_obras.csv
        ├── ordenacao_exploratoria_icm_vmda.csv
        ├── obras_sergipe_mensal.csv
        └── demais resumos
```
