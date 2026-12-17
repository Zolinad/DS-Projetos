import streamlit as st

# ✅ DEVE ser o primeiro comando Streamlit do app
st.set_page_config(
    page_title="Portfólio | Cientista de Dados",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Cabeçalho do portfólio (renderizado apenas aqui)
col_header, col_links = st.columns([4, 1])
with col_header:
    st.title("Cientista de Dados")
    st.markdown("Engenheiro de Controle e Automação | MBA em Data Science & Analytics")
    st.markdown("Portfólio de projetos com análise de dados, algoritmos de machine learning e business intelligence.")

with col_links:
    st.link_button("LINKEDIN", "https://www.linkedin.com/in/SEU_LINK_AQUI", use_container_width=True)
    st.link_button("GITHUB", "https://github.com/Zolinad", use_container_width=True)

st.divider()

# Navegação entre projetos
pg = st.navigation([
    st.Page("projeto-1-churn/app_churn.py", title="1. Predição de Churn", icon="👥"),
    st.Page("projeto-2-geomarketing/app_geo.py", title="2. Geomarketing", icon="🗺️"),
    st.Page("projeto-3-auditoria/app_audit.py", title="3. Auditoria Financeira", icon="🛡️"),
    st.Page("projeto-4-dashboard-kpi/app_kpi.py", title="4. Dashboard Estratégico", icon="📈"),
    st.Page("projeto-5-logistica/app_logist.py", title="5. Logística Real", icon="📦"),
])

pg.run()
