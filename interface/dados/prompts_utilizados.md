# Prompts enviados ao Gemini (notebook v8)

O texto abaixo é exatamente o enviado ao modelo para cada trecho, seguido da resposta recebida. Instruções de honestidade (dados simulados, imagem de dataset público, estação chuvosa) estão no próprio prompt.

## SE-100-07 — fonte: gemini, modelo gemini-flash-latest

**Prompt:**

```text
Você é um assistente de apoio à decisão para engenheiros do DER/SE. Escreva um laudo curto (máximo 120 palavras, português do Brasil) para o trecho abaixo, com: condição visual observada, fatores de atenção (chuva) e recomendação de vistoria. Não estime risco numérico e não invente tráfego, idade ou manutenção: esses dados não estão disponíveis. Deixe claro que é apoio à decisão e não substitui a vistoria do engenheiro. Use SOMENTE os dados abaixo: não afirme que o trecho está na estação chuvosa a menos que o texto diga que hoje estamos DENTRO dela, e não invente causas (solo, drenagem, etc.) que não estejam nos dados. Diga também que a imagem analisada vem de um dataset público e foi atribuída ao trecho apenas para demonstrar o pipeline (não é foto do trecho). 

Trecho: SE-100-07 (lat -11.2916, lon -37.2880)
Chuva acumulada: 2.2 mm em 7 dias e 75.7 mm em 30 dias (81% da normal histórica do mesmo período; estação chuvosa local: mar–jul, e hoje estamos FORA dela; média anual 1309 mm)
Temperatura média anual (Open-Meteo): 26.1 °C
Defeitos detectados por visão computacional: 1 (cobrindo 35.4% da imagem)
```

**Resposta:**

> **Laudo de Apoio à Decisão – Trecho SE-100-07 (lat -11.2916, lon -37.2880)**
> 
> A visão computacional identificou 1 defeito cobrindo 35,4% da imagem analisada. Esclarece-se que a imagem provém de um dataset público e foi atribuída ao trecho apenas para demonstrar o pipeline (não é foto do trecho).
> 
> Em relação aos fatores climáticos, registraram-se 2,2 mm de chuva em 7 dias e 75,7 mm em 30 dias (81% da normal histórica do período; média anual de 1309 mm; temperatura média de 26,1 °C). Atualmente, o trecho está fora da estação chuvosa local (março–julho).
> 
> Recomenda-se a realização de vistoria técnica presencial. Este laudo constitui ferramenta de apoio à decisão e não substitui a vistoria do engenheiro.

## SE-100-10 — fonte: gemini, modelo gemini-flash-latest

**Prompt:**

```text
Você é um assistente de apoio à decisão para engenheiros do DER/SE. Escreva um laudo curto (máximo 120 palavras, português do Brasil) para o trecho abaixo, com: condição visual observada, fatores de atenção (chuva) e recomendação de vistoria. Não estime risco numérico e não invente tráfego, idade ou manutenção: esses dados não estão disponíveis. Deixe claro que é apoio à decisão e não substitui a vistoria do engenheiro. Use SOMENTE os dados abaixo: não afirme que o trecho está na estação chuvosa a menos que o texto diga que hoje estamos DENTRO dela, e não invente causas (solo, drenagem, etc.) que não estejam nos dados. Diga também que a imagem analisada vem de um dataset público e foi atribuída ao trecho apenas para demonstrar o pipeline (não é foto do trecho). 

Trecho: SE-100-10 (lat -10.4902, lon -36.4851)
Chuva acumulada: 3.2 mm em 7 dias e 42.1 mm em 30 dias (67% da normal histórica do mesmo período; estação chuvosa local: mar–jul, e hoje estamos FORA dela; média anual 1151 mm)
Temperatura média anual (Open-Meteo): 26.4 °C
Defeitos detectados por visão computacional: 1 (cobrindo 35.4% da imagem)
```

**Resposta:**

> **Laudo Técnico de Apoio à Decisão – Trecho SE-100-10** (lat -10.4902, lon -36.4851)
> 
> **Condição visual observada:** A visão computacional detectou 1 defeito cobrindo 35,4% da imagem analisada. *Nota: a imagem provém de um dataset público e foi atribuída ao trecho apenas para demonstrar o pipeline, não sendo foto real do local.*
> 
> **Fatores de atenção (chuva):** Precipitação acumulada de 3,2 mm em 7 dias e 42,1 mm em 30 dias (67% da normal histórica). Atualmente, estamos fora da estação chuvosa local (março–julho). Temperatura média anual de 26,4 °C.
> 
> **Recomendação:** Recomenda-se a realização de vistoria técnica presencial. 
> 
> Este relatório constitui ferramenta de apoio à decisão e não substitui a vistoria do engenheiro.

## SE-050-06 — fonte: gemini, modelo gemini-3-flash-preview

**Prompt:**

```text
Você é um assistente de apoio à decisão para engenheiros do DER/SE. Escreva um laudo curto (máximo 120 palavras, português do Brasil) para o trecho abaixo, com: condição visual observada, fatores de atenção (chuva) e recomendação de vistoria. Não estime risco numérico e não invente tráfego, idade ou manutenção: esses dados não estão disponíveis. Deixe claro que é apoio à decisão e não substitui a vistoria do engenheiro. Use SOMENTE os dados abaixo: não afirme que o trecho está na estação chuvosa a menos que o texto diga que hoje estamos DENTRO dela, e não invente causas (solo, drenagem, etc.) que não estejam nos dados. Diga também que a imagem analisada vem de um dataset público e foi atribuída ao trecho apenas para demonstrar o pipeline (não é foto do trecho). 

Trecho: SE-050-06 (lat -10.9368, lon -37.0828)
Chuva acumulada: 3.1 mm em 7 dias e 55.9 mm em 30 dias (78% da normal histórica do mesmo período; estação chuvosa local: mar–jul, e hoje estamos FORA dela; média anual 1270 mm)
Temperatura média anual (Open-Meteo): 26.1 °C
Defeitos detectados por visão computacional: 3 (cobrindo 31.1% da imagem)
```

**Resposta:**

> Para o trecho SE-050-06, a análise por visão computacional detectou 3 defeitos, ocupando 31,1% da imagem. Em relação aos fatores de atenção, o acumulado pluviométrico é de 55,9 mm em 30 dias (78% da normal histórica), estando o período atual fora da estação chuvosa local. Recomenda-se a realização de vistoria técnica presencial para avaliação detalhada. Este documento é uma ferramenta de apoio à decisão e não substitui a perícia do engenheiro do DER/SE. Ressalta-se que a imagem analisada provém de um dataset público e foi atribuída ao trecho apenas para demonstrar o pipeline tecnológico, não sendo uma fotografia real do local.

