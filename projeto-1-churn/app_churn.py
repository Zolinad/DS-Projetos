import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import plotly.express as px
import shap

# --- 1. GERAR DADOS SINTÉTICOS ---
@st.cache_data
def gerar_dados():
    np.random.seed(42)
    n_linhas = 500
    data = {
        "Meses_de_Contrato": np.random.randint(1, 48, n_linhas),
        "Valor_Mensalidade": np.random.randint(50, 150, n_linhas),
        "Numero_Reclamacoes": np.random.randint(0, 5, n_linhas)
    }
    df = pd.DataFrame(data)
    df["Cancelou"] = np.where(
        (df["Numero_Reclamacoes"] > 2) |
        ((df["Valor_Mensalidade"] > 100) & (df["Meses_de_Contrato"] < 6)),
        1, 0
    )
    return df

df = gerar_dados()
X = df[["Meses_de_Contrato", "Valor_Mensalidade", "Numero_Reclamacoes"]]
y = df["Cancelou"]

# --- 2. TREINAR O MODELO ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(X_train, y_train)

# --- 3. AVALIAÇÃO DO MODELO ---
y_pred = modelo.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)
cm = confusion_matrix(y_test, y_pred)

# --- 4. IMPORTÂNCIA DAS VARIÁVEIS ---
importancias = modelo.feature_importances_
features = X.columns

# --- 5. EXPLICABILIDADE SHAP (Global) ---
explainer = shap.TreeExplainer(modelo)

# --- 6. INTERFACE DO APLICATIVO ---
st.title("Sistema de Predição de Churn")
st.markdown("""
Este modelo usa **Random Forest** para prever a probabilidade de um cliente cancelar o contrato (Churn).
Utilize os controles abaixo para simular perfis e entender os fatores de risco.
""")

with st.expander("🔍 Como o modelo funciona? (Clique para expandir)", expanded=False):
    st.markdown("""
    **1. Dados:** O modelo foi treinado com dados sintéticos de 500 clientes, contendo:
    - Tempo de casa (meses)
    - Valor da mensalidade
    - Número de reclamações

    **2. Algoritmo:** O **Random Forest** cria várias árvores de decisão e combina os resultados para melhorar a precisão. Cada árvore "vota" se o cliente vai cancelar ou não.

    **3. Regra de Churn:** Nos dados de treino, um cliente é marcado como cancelado se:
    - Teve mais de 2 reclamações, **OU**
    - Paga mensalidade > R$100 e tem menos de 6 meses de casa.

    **4. Saída:** O modelo retorna uma probabilidade (0 a 100%) de cancelamento. Quanto maior, maior o risco.
    """)

# Métricas de Desempenho
st.subheader("📊 Desempenho do Modelo")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Acurácia", f"{accuracy:.1%}")
col2.metric("Precisão", f"{precision:.1%}")
col3.metric("Recall", f"{recall:.1%}")
col4.metric("F1-Score", f"{f1:.1%}")

with st.expander("O que significam essas métricas?"):
    st.markdown("""
    - **Acurácia:** Percentual de acertos do modelo.
    - **Precisão:** Dos clientes que o modelo previu como cancelamento, quantos realmente cancelaram.
    - **Recall:** Dos clientes que realmente cancelaram, quantos o modelo conseguiu identificar.
    - **F1-Score:** Média harmônica entre precisão e recall.
    """)

# Matriz de Confusão
st.subheader("Matriz de Confusão")
fig_cm = px.imshow(
    cm,
    text_auto=True,
    labels=dict(x="Previsto", y="Real"),
    x=["Não Cancela", "Cancela"],
    y=["Não Cancela", "Cancela"],
    title="Matriz de Confusão (Teste)",
    color_continuous_scale="Blues"
)
st.plotly_chart(fig_cm, use_container_width=True)

# Importância das Variáveis
st.subheader("🎯 Quais fatores mais influenciam o Churn?")
fig_imp = px.bar(
    x=importancias,
    y=features,
    orientation="h",
    title="Importância das Variáveis (Feature Importance)",
    labels={"x": "Importância", "y": "Variável"},
    color=importancias,
    color_continuous_scale="Viridis"
)
fig_imp.update_layout(showlegend=False)
st.plotly_chart(fig_imp, use_container_width=True)
st.caption("Quanto maior a barra, mais importante a variável para o modelo.")

st.divider()

# Simulador Interativo
st.subheader("🧪 Simulador de Perfil do Cliente")
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Ajuste os parâmetros do cliente:**")
    meses = st.slider("Tempo de Casa (Meses)", 1, 48, 12)
    valor = st.slider("Valor da Mensalidade (R$)", 50, 150, 80)
    reclamacoes = st.slider("Número de Reclamações", 0, 5, 0)
    botao = st.button("Calcular Probabilidade", type="primary")

with col2:
    if botao:
        entrada = pd.DataFrame([[meses, valor, reclamacoes]], columns=X.columns)
        probabilidade = modelo.predict_proba(entrada)[0][1]

        st.metric(label="Risco de Churn", value=f"{probabilidade:.1%}")

        if probabilidade > 0.6:
            st.error("🔴 **RISCO ALTO:** Tendência de Cancelamento.")
            st.write("**Ação Recomendada:** Entrar em contato para oferecer desconto ou upgrade.")
        elif probabilidade > 0.3:
            st.warning("🟡 **RISCO MODERADO:** Atenção necessária.")
            st.write("**Ação Recomendada:** Monitorar e oferecer suporte proativo.")
        else:
            st.success("🟢 **RISCO BAIXO:** Cliente Fidelizado.")
            st.write("**Situação:** O cliente apresenta comportamento estável.")

        # Explicabilidade Local com SHAP
        st.subheader("🔎 Por que o modelo tomou essa decisão?")
        shap_values = explainer.shap_values(entrada)

        if isinstance(shap_values, list):
            shap_vals = shap_values[1][0]
        else:
            shap_vals = shap_values[0]

        df_shap = pd.DataFrame({
            "Variável": X.columns,
            "Contribuição": shap_vals
        }).sort_values(by="Contribuição", key=abs, ascending=True)

        fig_shap = px.bar(
            df_shap,
            x="Contribuição",
            y="Variável",
            orientation="h",
            title="Contribuição de cada fator para o risco",
            color="Contribuição",
            color_continuous_scale="RdBu_r"
        )
        fig_shap.update_layout(showlegend=False)
        st.plotly_chart(fig_shap, use_container_width=True)
        st.caption("Valores **positivos (vermelho)** aumentam o risco de churn; valores **negativos (azul)** diminuem.")

st.divider()

# --- 7. BASE DE DADOS (NOVO) ---
st.subheader("🗄️ Base de Dados Utilizada")
st.markdown("Inspeção dos registros sintéticos gerados para treinar e testar o modelo.")

total_clientes = len(df)
total_cancelados = int((df["Cancelou"] == 1).sum())
taxa_cancelamento = total_cancelados / total_clientes

c_base1, c_base2, c_base3 = st.columns(3)
c_base1.metric("Total de Registros", total_clientes)
c_base2.metric("Clientes que Cancelaram", total_cancelados)
c_base3.metric("Taxa de Churn na Base", f"{taxa_cancelamento:.1%}")

col_f1, col_f2 = st.columns(2)
with col_f1:
    filtro_status = st.selectbox(
        "Filtrar por Status:",
        ["Todos", "Somente Cancelou (1)", "Somente Ativos (0)"]
    )
with col_f2:
    min_reclamacoes = st.slider("Mínimo de Reclamações:", 0, 5, 0)

df_exibicao = df.copy()
if filtro_status == "Somente Cancelou (1)":
    df_exibicao = df_exibicao[df_exibicao["Cancelou"] == 1]
elif filtro_status == "Somente Ativos (0)":
    df_exibicao = df_exibicao[df_exibicao["Cancelou"] == 0]

df_exibicao = df_exibicao[df_exibicao["Numero_Reclamacoes"] >= min_reclamacoes]

st.dataframe(df_exibicao, use_container_width=True)
st.caption(f"Exibindo **{len(df_exibicao)}** de **{len(df)}** registros.")

# Download da base completa em CSV
csv_bytes = df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="📥 Baixar Base Completa (CSV)",
    data=csv_bytes,
    file_name="base_churn_sintetica.csv",
    mime="text/csv"
)

# --- 8. README (SEMPRE VISÍVEL) ---
PATH_README = "projeto-1-churn/readme.md"


def exibir_readme(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            conteudo = f.read()
        st.divider()
        st.subheader("Detalhes Técnicos e Metodologia (README)")
        st.markdown(conteudo)
    except FileNotFoundError:
        st.error("Documentação não encontrada.")


exibir_readme(PATH_README)
