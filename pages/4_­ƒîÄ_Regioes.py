import streamlit as st
from utils.helpers import load_data, apply_sidebar_filters, format_currency
from utils.charts import receita_por_estado, receita_por_regiao_treemap

st.set_page_config(page_title="Regiões", page_icon="🌎", layout="wide")
st.title("🌎 Análise Regional")

df = load_data()
if df.empty:
    st.error("Dataset não encontrado. Execute `python datasets/gerar_dataset.py`.")
    st.stop()

df_f = apply_sidebar_filters(df)
if df_f.empty:
    st.warning("Nenhum dado para os filtros selecionados.")
    st.stop()

st.plotly_chart(receita_por_regiao_treemap(df_f), use_container_width=True)
st.plotly_chart(receita_por_estado(df_f), use_container_width=True)

st.divider()
st.subheader("📋 Ranking de Cidades")
cidades = (df_f.groupby(["Cidade", "Estado", "Regiao"], as_index=False)
           .agg(Receita=("Valor_Total", "sum"), Pedidos=("ID_Venda", "nunique"))
           .sort_values("Receita", ascending=False))
cidades["Receita"] = cidades["Receita"].apply(format_currency)
st.dataframe(cidades, use_container_width=True)
