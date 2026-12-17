# Predição de Churn: Retenção de Clientes com Machine Learning

## Sobre o Projeto

Este projeto utiliza Machine Learning supervisionado para prever a probabilidade de cancelamento (Churn) de clientes. A partir de dados sintéticos de comportamento contratual, o modelo identifica perfis com alto risco de evasão e explica quais fatores mais contribuem para essa decisão.

## Funcionalidades

- **Simulador de Perfil do Cliente:** Ajuste interativo de tempo de casa (meses), valor da mensalidade e número de reclamações para estimar o risco de churn em tempo real.
- **Métricas de Avaliação:** Exibição de Acurácia, Precisão, Recall, F1-Score e Matriz de Confusão para validar a performance do classificador.
- **Importância das Variáveis (Feature Importance):** Gráfico de barras global indicando quais atributos mais influenciam o modelo Random Forest.
- **Explicabilidade Local com SHAP:** Gráfico individual que mostra o peso de cada variável na decisão específica para o cliente simulado (valores positivos aumentam o risco; negativos reduzem).
- **Explicação Didática Integrada:** Seção expansível explicando a lógica de negócio dos dados e o funcionamento do algoritmo.
- **Base de Dados Interativa:** Inspeção da base sintética de treino com resumo de balanceamento (total de registros, cancelamentos e taxa de churn), filtros por status e número de reclamações, além de botão para download da base completa em CSV.

## Lógica e Aplicabilidade (Transfer Learning)

O modelo utiliza **Random Forest** (ensemble de árvores de decisão) treinado com uma regra de negócio baseada em reclamações e tempo de contrato. A lógica de classificação binária e explicabilidade via SHAP é diretamente transferível para:

1. **Telecomunicações e SaaS:** Identificação proativa de clientes insatisfeitos para campanhas de retenção.
2. **Serviços Financeiros:** Previsão de encerramento de contas e oferta de upgrades personalizados.
3. **Varejo (CRM):** Segmentação de risco para programas de fidelidade e suporte prioritário.

## Stack Técnico

- **Streamlit:** Interface interativa.
- **Scikit-learn:** Treinamento do Random Forest e métricas de avaliação.
- **SHAP:** Explicabilidade do modelo (SHapley Additive exPlanations).
- **Plotly:** Visualizações interativas (Matriz de Confusão, Importância e SHAP).
- **Pandas:** Manipulação, filtragem e exportação da base de dados.
