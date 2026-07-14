"""
AI Business Intelligence Platform
Página inicial: visão executiva com KPIs e resumo do negócio.
"""
import streamlit as st
from utils.helpers import load_data, apply_sidebar_filters, kpi_row
from utils.charts import evolucao_vendas, faturamento_por_categoria, participacao_canal

st.set_page_config(
    page_title="AI Business Intelligence Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- CSS customizado ----------
st.markdown("""
    <style>
        .stMetric { background-color: rgba(45, 212, 191, 0.08); border-radius: 12px; padding: 10px; }
        div[data-testid="stSidebar"] { background-color: #0f172a; }
        h1, h2, h3 { color: #2dd4bf; }
    </style>
""", unsafe_allow_html=True)

st.title("📊 AI Business Intelligence Platform")
st.caption("Plataforma inteligente de análise de vendas, com KPIs, Machine Learning e assistente de IA.")

df = load_data()

if df.empty:
    st.error(
        "Não foi possível carregar `datasets/vendas_ecommerce.csv`. "
        "Execute `python datasets/gerar_dataset.py` para gerar o arquivo, ou adicione o seu próprio CSV "
        "seguindo o mesmo formato de colunas."
    )
    st.stop()

df_f = apply_sidebar_filters(df)

if df_f.empty:
    st.warning("Nenhum dado encontrado para os filtros selecionados.")
    st.stop()

st.header("Visão Executiva")
kpi_row(df_f)

st.divider()

col1, col2 = st.columns([2, 1])
with col1:
    st.plotly_chart(evolucao_vendas(df_f), use_container_width=True)
with col2:
    st.plotly_chart(participacao_canal(df_f), use_container_width=True)

st.plotly_chart(faturamento_por_categoria(df_f), use_container_width=True)

st.divider()
st.subheader("📌 Navegação")
st.markdown("""
Use o menu lateral (**Pages**) para explorar:

- **📈 Vendas** — evolução detalhada e sazonalidade
- **🛒 Produtos** — ranking, curva ABC e desempenho por categoria
- **👥 Clientes** — perfil demográfico e satisfação
- **🌎 Regiões** — receita por estado e região
- **📈 Machine Learning** — previsão de vendas futuras
- **🤖 Assistente IA** — pergunte sobre os dados em linguagem natural
- **📄 Relatórios** — exportação em CSV / Excel
""")

st.divider()
st.caption("Desenvolvido como projeto de portfólio — Ciência de Dados, BI e IA.")
