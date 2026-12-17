import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ❌ st.set_page_config REMOVIDO (fica apenas no app.py)


@st.cache_data
def gerar_dados_vendas():
    np.random.seed(42)
    datas = pd.date_range(start="2023-01-01", periods=365, freq="D")
    categorias = ["Eletrônicos", "Roupas", "Casa & Decoração", "Beleza", "Esportes"]
    regioes = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]

    registros = []
    for data in datas:
        for _ in range(5):
            cat = np.random.choice(categorias)
            reg = np.random.choice(regioes)
            qtd = np.random.randint(1, 10)
            preco = np.random.uniform(50, 800)
            registros.append({
                "Data": data,
                "Categoria": cat,
                "Regiao": reg,
                "Quantidade": qtd,
                "Faturamento": round(qtd * preco, 2)
            })

    return pd.DataFrame(registros)


df = gerar_dados_vendas()

st.title("Dashboard de Vendas")

# Filtros na sidebar
st.sidebar.header("Filtros do Dashboard")
anos = sorted(df["Data"].dt.year.unique())
anos_sel = st.sidebar.multiselect("Filtrar Ano", anos, default=anos)

regioes_sel = st.sidebar.multiselect(
    "Filtrar Região",
    sorted(df["Regiao"].unique()),
    default=sorted(df["Regiao"].unique())
)

df_filtrado = df[
    (df["Data"].dt.year.isin(anos_sel)) &
    (df["Regiao"].isin(regioes_sel))
]

# KPIs
faturamento_total = df_filtrado["Faturamento"].sum()
total_pedidos = len(df_filtrado)
ticket_medio = faturamento_total / total_pedidos if total_pedidos > 0 else 0

c1, c2, c3 = st.columns(3)
c1.metric("Faturamento Total", f"R$ {faturamento_total:,.2f}")
c2.metric("Total de Pedidos", f"{total_pedidos:,}".replace(",", "."))
c3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")

st.divider()

# Gráfico de evolução temporal
st.subheader("Evolução do Faturamento")
df_tempo = df_filtrado.groupby("Data", as_index=False)["Faturamento"].sum()
fig_linha = px.line(df_tempo, x="Data", y="Faturamento", title="Faturamento Diário")
st.plotly_chart(fig_linha, use_container_width=True)

# Gráficos por categoria e região
col1, col2 = st.columns(2)

with col1:
    df_cat = df_filtrado.groupby("Categoria", as_index=False)["Faturamento"].sum().sort_values("Faturamento", ascending=False)
    fig_cat = px.bar(df_cat, x="Categoria", y="Faturamento", title="Faturamento por Categoria")
    st.plotly_chart(fig_cat, use_container_width=True)

with col2:
    df_reg = df_filtrado.groupby("Regiao", as_index=False)["Faturamento"].sum()
    fig_reg = px.pie(df_reg, names="Regiao", values="Faturamento", title="Participação por Região")
    st.plotly_chart(fig_reg, use_container_width=True)

st.divider()

PATH_README = "projeto-4-dashboard-kpi/readme.md"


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
