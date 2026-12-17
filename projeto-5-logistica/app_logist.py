import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ❌ st.set_page_config REMOVIDO (fica apenas no app.py)


@st.cache_data
def gerar_dados_logistica():
    np.random.seed(42)
    n = 1000

    anos = np.random.choice([2016, 2017, 2018], n, p=[0.2, 0.4, 0.4])
    meses = np.random.randint(1, 13, n)
    dias = np.random.randint(1, 28, n)
    datas_compra = pd.to_datetime(dict(year=anos, month=meses, day=dias))

    lead_time = np.random.gamma(shape=4, scale=3, size=n)  # dias de entrega
    prioridade = np.random.choice(["Baixa", "Média", "Alta"], n, p=[0.3, 0.5, 0.2])

    return pd.DataFrame({
        "Data_Compra": datas_compra,
        "Ano": anos,
        "Lead_Time_Dias": np.round(lead_time, 1),
        "Prioridade": prioridade
    })


df = gerar_dados_logistica()

st.title("Logística de Comércio Real: Estatísticas do Tempo de Entrega")
st.markdown("Análise Exploratória de Dados (EDA) focada em métricas logísticas e Lead Time.")

# Filtro na sidebar
st.sidebar.header("Filtros")
anos_sel = st.sidebar.multiselect(
    "Filtrar Ano da Compra",
    sorted(df["Ano"].unique()),
    default=sorted(df["Ano"].unique())
)

df_filtrado = df[df["Ano"].isin(anos_sel)]

if df_filtrado.empty:
    st.warning("Selecione pelo menos um ano para visualizar os dados.")
    st.stop()

st.subheader("Tabela Estatística Dinâmica")
st.dataframe(df_filtrado["Lead_Time_Dias"].describe().to_frame().T, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Histograma Anotado")
    media = df_filtrado["Lead_Time_Dias"].mean()
    mediana = df_filtrado["Lead_Time_Dias"].median()

    fig_hist = px.histogram(
        df_filtrado,
        x="Lead_Time_Dias",
        nbins=30,
        title="Distribuição do Tempo de Entrega (Lead Time)",
        labels={"Lead_Time_Dias": "Dias"}
    )
    fig_hist.add_vline(x=media, line_dash="dash", line_color="red", annotation_text=f"Média: {media:.1f}")
    fig_hist.add_vline(x=mediana, line_dash="dot", line_color="blue", annotation_text=f"Mediana: {mediana:.1f}")
    st.plotly_chart(fig_hist, use_container_width=True)

with col2:
    st.subheader("Box Plot por Prioridade")
    fig_box = px.box(
        df_filtrado,
        x="Prioridade",
        y="Lead_Time_Dias",
        color="Prioridade",
        title="Outliers e Dispersão por Prioridade de Envio"
    )
    st.plotly_chart(fig_box, use_container_width=True)

st.divider()

PATH_README = "projeto-5-logistica/readme.md"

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
