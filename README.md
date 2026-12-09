
# B3 Market Intelligence | Quantitative Analytics

![Market Intelligence](cover.svg)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![Data Science](https://img.shields.io/badge/Data_Science-6366F1?style=for-the-badge)
![Data Analytics](https://img.shields.io/badge/Data_Analytics-0891B2?style=for-the-badge)
![Data Engineering](https://img.shields.io/badge/Data_Engineering-334155?style=for-the-badge)
![AI Assisted](https://img.shields.io/badge/AI_Assisted-10A37F?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-4.2.2-blue?style=for-the-badge)
![Academic Project](https://img.shields.io/badge/Academic_Project-Alura-051933?style=for-the-badge)

> Projeto acadêmico independente de Data Science, Data Analytics e análise quantitativa aplicado ao mercado financeiro brasileiro.

## Sobre o projeto

Durante meus estudos de Data Science na Alura, decidi explorar um desafio prático: transformar registros históricos do mercado financeiro em informações organizadas, compreensíveis e úteis para análise.

O projeto reúne processamento de dados em Python, conceitos estatísticos, indicadores financeiros e um dashboard interativo desenvolvido em HTML, CSS e JavaScript.

Meu objetivo é aprender como diferentes etapas de um projeto de dados se conectam, desde a extração até a apresentação dos resultados.

## Base de dados

| Indicador | Base local de referência |
|---|---:|
| Ativos analisados | 30 |
| Agrupamentos analíticos | 10 |
| Registros processados | 6.840 |
| Pregões observados | 228 |
| Período | 02/01/2026 a 01/12/2026 |
| Dados sintéticos | Nenhum |
| Pontos de Atenção | 57 |

Fonte: registros históricos COTAHIST fornecidos para o estudo.

As cotações não estão incluídas na edição pública do projeto.

## Arquitetura

```mermaid
flowchart LR
    A[COTAHIST] --> B[Pipeline Python]
    B --> C[Limpeza e validação]
    C --> D[JSON processado]
    D --> E[Motor analítico]
    E --> F[Dashboard HTML]
    F --> G[Visualizações e insights]
```

## Funcionalidades

- Filtros por ativo, setor e período.
- Análise de tendências temporais.
- Comparações entre períodos equivalentes.
- Desempenho em Base 100.
- Médias móveis e bandas de Bollinger.
- Indicadores RSI, MACD e ATR.
- Volatilidade, Drawdown, VaR e CVaR.
- Correlação de Pearson.
- Identificação de Pontos de Atenção.
- Monitoramento cambial via AwesomeAPI.
- Exportação de gráficos em PNG e dados em CSV.
- Interface responsiva para computadores e celulares.

## Visualizações do dashboard

As capturas abaixo serão disponibilizadas após esclarecimento das condições de redistribuição das informações da fonte.

<!--
## Visão executiva

![Visão executiva](images/01_visao_executiva.png)

<details>
<summary>Desempenho setorial</summary>

![Desempenho setorial](images/02_desempenho_setorial.png)

</details>

<details>
<summary>Análise técnica</summary>

![Análise técnica](images/03_analise_tecnica.png)

</details>

<details>
<summary>Pontos de Atenção</summary>

![Pontos de Atenção](images/04_pontos_de_atencao.png)

</details>

<details>
<summary>Risco quantitativo</summary>

![Risco quantitativo](images/05_risco_quantitativo.png)

</details>
-->

## Principais aprendizados

Um dos principais aprendizados durante o desenvolvimento foi compreender que uma base estruturalmente válida não garante, por si só, uma interpretação financeira correta.

Na base local, foram identificados 57 movimentos diários com variação absoluta igual ou superior a 10%, dos quais 38 (66,67%) estavam concentrados em três pregões.

Esses resultados reforçam a importância de investigar eventos societários, verificar fontes independentes e reconhecer as limitações dos indicadores antes de formular conclusões.

## Execução local

Requisitos: Python 3.11 ou superior e arquivo COTAHIST obtido localmente.

```bash
python pipeline.py COTAHIST_A2026.ZIP
python -m http.server 8000
```

Acesse:

http://localhost:8000

Após o processamento, abra `index.local.html` ou importe o arquivo `dashboard_data.json` pelo dashboard.

Consulte [TESTS.md](TESTS.md) para conhecer os testes realizados e suas limitações.

## Limitações

- Preços não ajustados por proventos ou eventos societários.
- Validação independente das cotações pendente.
- Agrupamentos setoriais de natureza analítica, não oficiais.
- A Base 100 não representa o Ibovespa.
- Não possui modelos preditivos validados.
- Atualização automática das cotações históricas ainda não implementada.
- Condições de redistribuição dos dados pendentes de esclarecimento.

O projeto possui finalidade exclusivamente educacional e não constitui recomendação de investimento.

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

*Projeto acadêmico independente, desenvolvido para fins educacionais e demonstração de aprendizado. Sem vínculo institucional com a B3.*
