# B3 Market Intelligence | Quantitative Analytics

![Capa](cover.svg)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black) ![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white) ![CSS](https://img.shields.io/badge/CSS-1572B6) ![Data%20Science](https://img.shields.io/badge/Data_Science-673AB7) ![AI%20Assisted](https://img.shields.io/badge/AI_Assisted-10A37F)

[![Dashboard](https://img.shields.io/badge/ACESSAR_DASHBOARD-0284C7?style=for-the-badge)](https://callout84.github.io/B3-Market-Intelligence/)

**v4.2.1 — edição local e edição pública sem cotações.**

## Objetivo
Transformar registros históricos COTAHIST em análises de tendências, risco e qualidade de dados. Projeto educacional independente, sem vínculo com a B3.

## Arquitetura e funcionalidades
COTAHIST → pipeline Python → JSON validado estruturalmente → HTML/JavaScript. Inclui Base 100, análise setorial, RSI, MACD, ATR, Bollinger, VaR, CVaR, correlação, filtros, exportação, comparações temporais e tooltips explicativos.

## Base e qualidade
Na base local de referência (não incluída nesta edição): 30 ativos, 10 agrupamentos analíticos, 6.840 registros, 228 sessões observadas (02/01 a 01/12/2026). 57 movimentos diários absolutos ≥10%; 38 (66,67%) em três sessões. Nenhum dado sintético. Preços não ajustados, validação independente pendente; análises exploratórias exigem consentimento. A Base 100 não é o Ibovespa.

## Execução local
Com Python 3.11+ e arquivo oficial obtido localmente:

```bash
python pipeline.py COTAHIST_A2026.ZIP
python -m http.server 8000
```

Abra http://localhost:8000. A edição pública não contém cotações. Após executar o pipeline, abra index.local.html ou importe dashboard_data.json pelo painel. Não envie esses arquivos gerados ao GitHub. Consulte TESTS.md para os limites dos testes.

## Autor
Hewerson Francelino — estudante de Data Science pela Alura, sem formação superior ou experiência profissional formal na área. Projeto desenvolvido com apoio do ChatGPT em arquitetura, código, limpeza, validação, análise, automação do processamento e documentação, como ferramenta de aprendizado.

## Limitações
Eventos corporativos, validação externa, classificação setorial oficial, atualização programada e direitos de redistribuição pendentes. Não publicar o JSON, HTML com dados embutidos ou ZIP antes de esclarecer os direitos. Não constitui recomendação de investimento.


### v4.2.2
Navegacao lateral direciona para o aviso de qualidade quando a analise esta bloqueada; apos consentimento, abre a secao solicitada. Governanca permanece acessivel.
