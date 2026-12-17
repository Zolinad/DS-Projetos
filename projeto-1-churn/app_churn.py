import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import plotly.express as px
import plotly.graph_objects as go
import shap

# 1. Gerar dados
@st.cache_data
def gerar_dados():
    np.random.seed(42)
    n = 500
    data = {
        'Meses_de_Contrato': np.random.randint(1, 48, n),
        'Valor_Mensalidade': np.random.randint(50, 150, n),
        'Numero_Reclamacoes': np.random.randint(0, 5, n)
    }
    df = pd.DataFrame(data)
    df['Cancelou'] = np.where(
        (df['Numero_Reclamacoes'] > 2) |
        ((df['Valor_Mensalidade'] > 100) & (df['Meses_de_Contrato'] < 6)),
        1, 0
    )
    return df

df = gerar_dados()
X = df[['Meses_de_Contrato', 'Valor_Mensalidade', 'Numero_Reclamacoes']]
y = df['Cancelou']

# 2. Dividir e treinar
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(X_train, y_train)

# 3. Avaliar
y_pred = modelo.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)
cm = confusion_matrix(y_test, y_pred)

# 4. Importância das features
importancias = modelo.feature_importances_
features = X.columns

# 5. SHAP explainer
explainer = shap.TreeExplainer(modelo)

# 6. Interface
st.title("Sistema de Predição de Churn")
st.markdown("...")

# Seção "Como funciona"
with st.expander("🔍 Como o modelo funciona?"):
    st.markdown("""
    ... explicação ...
    """)

# Métricas
st.subheader("📊 Desempenho do Modelo")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Acurácia", f"{accuracy:.2%}")
col2.metric("Precisão", f"{precision:.2%}")
col3.metric("Recall", f"{recall:.2%}")
col4.metric("F1-Score", f"{f1:.2%}")

# Matriz de confusão
fig_cm = px.imshow(cm, text_auto=True, labels=dict(x="Previsto", y="Real"), x=['Não Cancela', 'Cancela'], y=['Não Cancela', 'Cancela'], title="Matriz de Confusão")
st.plotly_chart(fig_cm, use_container_width=True)

# Importância das features
st.subheader("🎯 Quais fatores mais influenciam o churn?")
fig_imp = px.bar(x=features, y=importancias, labels={'x': 'Feature', 'y': 'Importância'}, title="Importância das Variáveis (Feature Importance)")
st.plotly_chart(fig_imp, use_container_width=True)

# Simulador
st.subheader("🧪 Simulador de Perfil do Cliente")
col1, col2 = st.columns(2)
with col1:
    meses = st.slider("Tempo de Casa (Meses)", 1, 48, 12)
    valor = st.slider("Valor da Mensalidade (R$)", 50, 150, 80)
    reclamacoes = st.slider("Número de Reclamações", 0, 5, 0)
    botao = st.button("Calcular Probabilidade", type="primary")

with col2:
    if botao:
        entrada = pd.DataFrame([[meses, valor, reclamacoes]], columns=X.columns)
        prob = modelo.predict_proba(entrada)[0][1]
        st.metric("Risco de Churn", f"{prob:.1%}")
        if prob > 0.6:
            st.error("🔴 Risco Alto")
        elif prob > 0.3:
            st.warning("🟡 Risco Moderado")
        else:
            st.success("🟢 Risco Baixo")
        
        # Explicação local com SHAP
        st.subheader("🔎 Por que o modelo tomou essa decisão?")
        shap_values = explainer.shap_values(entrada)
        # Para classificação binária, shap_values pode ser uma lista [class0, class1] ou array
        # Vamos lidar com ambos
        if isinstance(shap_values, list):
            shap_vals = shap_values[1][0]  # classe 1 (churn)
        else:
            shap_vals = shap_values[0]
        
        # Criar DataFrame para plot
        df_shap = pd.DataFrame({
            'Feature': X.columns,
            'Contribuição': shap_vals
        }).sort_values(by='Contribuição', key=abs, ascending=True)
        
        fig_shap = px.bar(df_shap, x='Contribuição', y='Feature', orientation='h', title="Contribuição de cada fator para o risco", color='Contribuição', color_continuous_scale='RdBu_r')
        st.plotly_chart(fig_shap, use_container_width=True)
        st.caption("Valores positivos (vermelho) aumentam o risco de churn; valores negativos (azul) diminuem.")
