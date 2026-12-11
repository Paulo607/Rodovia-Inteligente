# Rodovia Inteligente

Projeto acadêmico de apoio à análise e à priorização da manutenção rodoviária em Sergipe, reunindo experimentos de visão computacional e integração de dados de infraestrutura.

## Estrutura

```text
Rodovia-Inteligente/
├── notebooks/
│   └── rodovia_inteligente.ipynb
└── interface/
    ├── app.py
    ├── requirements.txt
    ├── README.md
    └── dados/
        ├── métricas, tabelas e laudos
        ├── gráficos e imagens dos experimentos
        └── integracao_dnit/
```

## Notebook principal

O notebook em `notebooks/rodovia_inteligente.ipynb` contém o pipeline experimental. Foi desenvolvido para Google Colab e utiliza Secrets para credenciais externas.

Antes de executar no Colab:
1. Abra o notebook no Google Colab.
2. Disponibilize os arquivos de entrada exigidos pelo notebook.
3. Cadastre as credenciais necessárias em **Secrets** no Colab (por exemplo, `ROBOFLOW_API_KEY` e `GEMINI_API_KEY`).
4. Execute as células na ordem apresentada.

**Não coloque chaves de API, tokens ou senhas diretamente no notebook.** Use os Secrets do Colab.

## Interface demonstrativa

A aplicação Streamlit apresenta resultados previamente processados pelo notebook. Ela não reexecuta o pipeline, não treina modelos e não faz novas chamadas ao Gemini.

Para executar no Windows, abra um terminal dentro da pasta `interface` e rode:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Acesse `http://localhost:8501`.

## Limitações importantes

- O ranking ICM + VMDa é exploratório e não representa metodologia oficial do DNIT.
- As imagens públicas associadas aos trechos SE-050/SE-100 não são fotografias georreferenciadas dessas rodovias.
- A avaliação dos detectores usa uma amostra pequena; os resultados são experimentais.
- A interface apresenta arquivos de resultados já gerados; não realiza inferência de novas imagens.
- Não há validação longitudinal suficiente para afirmar previsão confiável da deterioração futura.

## Dados e credenciais

Os arquivos de resultados utilizados pela interface estão em `interface/dados/`. Arquivos de entrada de terceiros e conjuntos de dados brutos não foram incluídos neste pacote. Consulte as fontes e condições de licença originais antes de redistribuir qualquer conjunto de dados.

Nunca publique credenciais, tokens, arquivos `.env` ou dados pessoais no repositório.
