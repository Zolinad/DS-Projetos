# Dashboard Estratégico de Vendas e KPIs

## Sobre o Projeto

Painel executivo de Business Intelligence focado em monitoramento de vendas, faturamento e desempenho comercial. O sistema consolida dados sintéticos de múltiplas categorias e regiões para fornecer uma visão gerencial rápida e interativa.

## Funcionalidades

- **Filtros Executivos:** Seleção dinâmica de Anos e Regiões na barra lateral.
- **KPIs Principais:** Cartões de Faturamento Total, Total de Pedidos e Ticket Médio recalculados em tempo real.
- **Evolução Temporal:** Gráfico de linha do faturamento diário para acompanhamento de tendências e sazonalidade.
- **Faturamento por Categoria:** Ranking em barras verticais das categorias mais rentáveis.
- **Participação por Região:** Gráfico de pizza (donut/pie) mostrando a distribuição percentual de receita entre as regiões.

## Lógica e Aplicabilidade (Transfer Learning)

O dashboard replica a estrutura de acompanhamento gerencial (Sales Performance Management). A lógica de agregação e filtragem é transferível para:

1. **Varejo e E-commerce:** Acompanhamento diário de metas e mix de produtos.
2. **Indústria:** Monitoramento de faturamento por região de atuação e linha de produto.
3. **Gestão Comercial:** Análise de ticket médio e volume de pedidos para decisões de precificação e estoque.

## Stack Técnico

- **Streamlit:** Layout do dashboard e filtros.
- **Pandas / NumPy:** Geração e agregação de séries temporais sintéticas.
- **Plotly Express:** Gráficos de linha, barras e pizza.
