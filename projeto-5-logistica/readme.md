# Logística: Estatísticas do Tempo de Entrega

## Sobre o Projeto

Este projeto realiza uma Análise Exploratória de Dados (EDA) focada em métricas logísticas, especificamente no **Lead Time** (tempo de entrega).

Utilizando dados sintéticos baseados em datasets reais de E-Commerce, o sistema calcula estatísticas descritivas fundamentais (Média, Desvio Padrão, Quartis) e visualiza a distribuição e o comportamento operacional das entregas.

## Funcionalidades

- **Tabela Estatística Dinâmica:** Replicação visual do comando `describe()` do Pandas, apresentando métricas de tendência central e dispersão em tempo real.
- **Histograma Anotado:** Visualização da frequência de prazos com linhas verticais destacando a Média e a Mediana para identificar assimetrias (Skewness).
- **Box Plot (Diagrama de Caixa):** Ferramenta crucial para visualização de Outliers (valores discrepantes), segmentados por prioridade de envio.
- **Filtro Temporal:** Seleção de anos da compra na barra lateral.

## Lógica e Aplicabilidade (Transfer Learning)

O domínio de estatística descritiva e análise de distribuição é vital para qualquer operação que dependa de prazos e regularidade:

1. **Logística Privada:** Análise de SLA de transportadoras e identificação de gargalos por prioridade.
2. **Manutenção:** Tempo médio para reparo (MTTR) de equipamentos e controle de outliers.
3. **Atendimento (SAC):** Monitoramento de tempo de resposta e resolução de chamados.

## Stack Técnico

- **Streamlit:** Interface interativa.
- **Pandas / NumPy:** Geração de dados com distribuição Gamma e estatísticas descritivas.
- **Plotly Express:** Histograma e Box Plot interativos.
