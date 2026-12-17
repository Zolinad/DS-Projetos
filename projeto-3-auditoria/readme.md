# Auditoria Financeira e Detecção de Anomalias com IA

## Sobre o Projeto

Sistema de auditoria contínua utilizando Machine Learning Não-Supervisionado (**Isolation Forest**) para identificar gastos corporativos desviantes do padrão (outliers) em transações financeiras.

## Funcionalidades

- **Painel de Sensibilidade:** Controle deslizante na barra lateral para ajustar a proporção esperada de anomalias (contaminação do modelo).
- **KPIs de Auditoria:** Total de transações analisadas, quantidade de anomalias detectadas e valor total em risco.
- **Dispersão Temporal:** Gráfico de série temporal destacando visualmente transações suspeitas em vermelho contra o comportamento normal em cinza.
- **Relatório de Suspeitas:** Tabela ordenada por valor das transações marcadas como anomalias.
- **Ranking por Departamento:** Gráfico de barras horizontais indicando quais áreas concentram mais alertas.

## Lógica e Aplicabilidade (Transfer Learning)

O algoritmo aprende o padrão geométrico dos gastos normais e isola pontos que exigem menos árvores para serem separados. A abordagem não requer rótulos prévios de fraude, sendo aplicável em:

1. **Controladoria e Compliance:** Monitoramento de despesas de viagem, reembolsos e compras corporativas.
2. **Prevenção a Fraudes:** Detecção de desvios em cartões corporativos e pagamentos a fornecedores.
3. **Auditoria Interna:** Priorização de notas e lançamentos atípicos para análise manual.

## Stack Técnico

- **Streamlit:** Interface de auditoria.
- **Scikit-learn (`IsolationForest`):** Detecção de anomalias.
- **Plotly:** Gráficos de dispersão e barras.
