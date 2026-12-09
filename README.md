
# B3 Market Intelligence | Quantitative Analytics

![Market Intelligence](cover.svg)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-334155?style=for-the-badge&logo=json&logoColor=white)
![Data Science](https://img.shields.io/badge/Data_Science-6366F1?style=for-the-badge)
![Data Analytics](https://img.shields.io/badge/Data_Analytics-0891B2?style=for-the-badge)
![Data Engineering](https://img.shields.io/badge/Data_Engineering-334155?style=for-the-badge)
![AI Assisted](https://img.shields.io/badge/AI_Assisted-10A37F?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-4.2.2-0284C7?style=for-the-badge)
![Student](https://img.shields.io/badge/Student-Alura-051933?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Academic_Project-2DD4BF?style=for-the-badge)

> Projeto acadêmico independente de Data Science, Data Analytics e análise quantitativa aplicado ao mercado financeiro brasileiro.

---

## Sobre o projeto

Durante meus estudos de Data Science na Alura, decidi explorar um desafio prático: como transformar uma grande quantidade de registros históricos do mercado financeiro em informações organizadas, compreensíveis e úteis para análise?

A partir desse desafio, desenvolvi o **B3 Market Intelligence**, um dashboard interativo que reúne processamento de dados, estatística, análise financeira, visualização e governança de dados.

Meu objetivo é compreender como as diferentes etapas de um projeto de dados se conectam, desde a extração e validação dos registros até a interpretação e comunicação dos resultados.

Este trabalho representa uma etapa da minha evolução como estudante, e não uma solução financeira profissional definitiva.

## Problema de negócio

Dados financeiros isolados não são suficientes para compreender o comportamento do mercado.

O projeto busca explorar questões como:

- Como os ativos se comportaram ao longo do tempo?
- Quais agrupamentos apresentaram maiores variações?
- Como a volatilidade influencia a interpretação dos resultados?
- Existem movimentos atípicos que precisam ser investigados?
- Qual é o impacto da qualidade dos dados sobre os indicadores financeiros?

## Base de dados

| Indicador | Base local de referência |
|---|---:|
| Ativos analisados | 30 |
| Agrupamentos analíticos | 10 |
| Registros processados | 6.840 |
| Pregões observados | 228 |
| Início do período | 02/01/2026 |
| Final do período | 01/12/2026 |
| Pontos de Atenção | 57 |
| Dados sintéticos | Nenhum |

**Fonte:** registros históricos COTAHIST fornecidos para o estudo.

Os arquivos originais e as cotações processadas não fazem parte do pacote de código destinado à publicação.

## Arquitetura do projeto

```mermaid
flowchart TD
    A[Dados históricos COTAHIST] --> B[Pipeline Python]
    B --> C[Extração e limpeza]
    C --> D[Validação e qualidade]
    D --> E[JSON processado]
    E --> F[Motor analítico JavaScript]
    F --> G[Indicadores e estatística]
    G --> H[Dashboard interativo]
    H --> I[Visualizações e insights]
```

## Competências exploradas

| Área | Aplicação no projeto |
|---|---|
| Data Engineering | Extração, processamento, validação e rastreabilidade |
| Data Analytics | KPIs, tendências temporais e comparações |
| Data Science | Estatística, volatilidade, correlação e análise de risco |
| Data Visualization | Gráficos interativos e dashboard responsivo |
| Data Governance | Qualidade, limitações e procedência dos dados |
| Desenvolvimento Web | HTML, CSS, JavaScript e SVG |

## Funcionalidades

- Filtros por ativo, setor e período.
- Análise de tendências temporais.
- Comparações entre períodos equivalentes.
- Desempenho em Base 100.
- Variações absolutas e percentuais.
- Candlestick e médias móveis.
- Bandas de Bollinger.
- Indicadores RSI, MACD e ATR.
- Volatilidade e Drawdown.
- Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Correlação de Pearson.
- Identificação de Pontos de Atenção.
- Monitoramento cambial via AwesomeAPI.
- Exportação de gráficos em PNG.
- Exportação de dados em CSV.
- Interface responsiva.
- Importação local de dados processados.

---

## Visualizações do dashboard

Capturas da versão local, utilizando a base histórica de referência. Os resultados possuem caráter exploratório e estão sujeitos às limitações metodológicas descritas neste documento.

### 01 — Visão executiva

![Visão executiva](images/01_visao_executiva.png)

Painel de acompanhamento dos principais indicadores, tendências temporais, desempenho e comportamento da amostra analisada.

<details>
<summary><strong>02 — Desempenho setorial</strong></summary>

<br>

![Desempenho setorial](images/02_desempenho_setorial.png)

Comparação entre agrupamentos analíticos, permitindo identificar diferenças de desempenho e comportamento dos ativos.

</details>

<details>
<summary><strong>03 — Análise técnica</strong></summary>

<br>

![Análise técnica](images/03_analise_tecnica.png)

Exploração de Candlestick, médias móveis, bandas de Bollinger, RSI, MACD e ATR.

</details>

<details>
<summary><strong>04 — Pontos de Atenção</strong></summary>

<br>

![Pontos de Atenção](images/04_pontos_de_atencao.png)

Identificação de movimentos atípicos que necessitam de investigação adicional antes de qualquer interpretação financeira conclusiva.

</details>

<details>
<summary><strong>05 — Risco quantitativo</strong></summary>

<br>

![Risco quantitativo](images/05_risco_quantitativo.png)

Aplicação de conceitos estatísticos para explorar volatilidade, risco histórico e correlação entre ativos.

</details>

---

## Principais aprendizados

Durante o desenvolvimento, compreendi que uma base estruturalmente válida não garante, por si só, uma interpretação financeira correta.

Na base local de referência, foram identificados 57 movimentos diários com variação absoluta igual ou superior a 10%.

Dessas ocorrências, 38 (66,67%) estavam concentradas em apenas três pregões.

Essa concentração representa um Ponto de Atenção relevante, pois movimentos extremos podem influenciar significativamente os indicadores de retorno, volatilidade e risco.

Não é possível determinar suas causas sem cruzar os registros com informações adicionais.

### Possibilidades de investigação

| Pergunta | Cruzamento recomendado |
|---|---|
| Os movimentos representam perdas econômicas efetivas? | Eventos societários e preços ajustados |
| Por que vários ativos oscilaram nas mesmas datas? | Notícias e calendário econômico |
| Os indicadores de risco estão sendo superestimados? | Séries ajustadas e análise de sensibilidade |

## Estrutura do repositório

```text
Market-Intelligence-Analytics/
│
├── images/
│   ├── 01_visao_executiva.png
│   ├── 02_desempenho_setorial.png
│   ├── 03_analise_tecnica.png
│   ├── 04_pontos_de_atencao.png
│   └── 05_risco_quantitativo.png
│
├── index.html
├── template.html
├── pipeline.py
├── cover.svg
├── README.md
├── TESTS.md
└── .gitignore
```

## Execução local

### Requisitos

- Python 3.11 ou superior.
- Navegador atualizado.
- Arquivo histórico COTAHIST obtido localmente.

### Processamento dos dados

```bash
python pipeline.py COTAHIST_A2026.ZIP
```

### Inicialização do dashboard

```bash
python -m http.server 8000
```

Acesse:

http://localhost:8000

Após o processamento, abra o arquivo `index.local.html` ou importe o `dashboard_data.json` pelo dashboard.

Não envie os arquivos de dados gerados ao repositório público enquanto as condições de redistribuição permanecerem pendentes.

## Qualidade e testes

O projeto incorpora controles de qualidade e validação, incluindo:

- Verificação estrutural dos registros.
- Identificação de duplicidades.
- Validação de datas e preços.
- Rastreabilidade da fonte por SHA-256.
- Tratamento de períodos sem registros.
- Validação da importação JSON.
- Testes de filtros e exportações.
- Testes de responsividade.
- Identificação de movimentos atípicos.

Consulte o arquivo [TESTS.md](TESTS.md) para conhecer os testes executados e suas limitações.

## Limitações

- Preços não ajustados por proventos ou eventos societários.
- Validação independente das cotações pendente.
- Agrupamentos setoriais analíticos, não oficiais.
- A Base 100 não representa o Ibovespa.
- Indicadores de risco sujeitos à qualidade da base.
- Ausência de modelos preditivos validados.
- Atualização automática das cotações históricas ainda não implementada.
- Condições de redistribuição dos dados pendentes de esclarecimento.

## Próximas evoluções

- Ampliação do histórico de dados.
- Integração de novas fontes financeiras.
- Validação de eventos societários.
- Automação do processamento.
- Estudos de séries temporais.
- Exploração de modelos estatísticos e Machine Learning.
- Ampliação dos testes automatizados.

Essas melhorias fazem parte do meu planejamento de aprendizado e ainda não representam funcionalidades implementadas.

---

## Sobre o desenvolvedor

**Hewerson Francelino — Estudante de Data Science | Alura**

Sou estudante iniciante de Data Science, em transição de carreira e em busca da minha primeira oportunidade profissional na área de dados.

Atualmente, não possuo formação superior na área nem experiência profissional em Data Science ou Data Analytics. Estou desenvolvendo minhas competências por meio de cursos, estudos independentes e projetos práticos.

Este projeto foi desenvolvido com o apoio de inteligência artificial (ChatGPT), utilizada como ferramenta auxiliar no aprendizado, planejamento, implementação, revisão de código, testes e documentação.

Reconheço que ainda tenho muito a aprender e estou aberto a feedbacks, orientações e oportunidades que contribuam para minha evolução profissional.

### Objetivo profissional

- Analista de Dados Júnior
- Analista de BI Júnior
- Cientista de Dados Júnior

**Portfólio:** [GitHub — Callout84](https://github.com/Callout84)

---

*Projeto acadêmico independente, desenvolvido para fins educacionais e demonstração de aprendizado.*

*Sem vínculo institucional com a B3. Os resultados apresentados não constituem recomendação de investimento.*
