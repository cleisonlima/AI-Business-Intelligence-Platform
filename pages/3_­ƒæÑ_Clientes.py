import streamlit as st
import plotly.express as px
from utils.helpers import load_data, apply_sidebar_filters, format_currency
from utils.charts import distribuicao_idade, forma_pagamento

st.set_page_config(page_title="Clientes", page_icon="👥", layout="wide")
st.title("👥 Análise de Clientes")

df = load_data()
if df.empty:
    st.error("Dataset não encontrado. Execute `python datasets/gerar_dataset.py`.")
    st.stop()

df_f = apply_sidebar_filters(df)
if df_f.empty:
    st.warning("Nenhum dado para os filtros selecionados.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("👥 Clientes Únicos", df_f["Cliente"].nunique())
col2.metric("🎂 Idade Média", f"{df_f['Idade_Cliente'].mean():.0f} anos")
col3.metric("⭐ Satisfação Média", f"{df_f['Satisfacao_Cliente'].mean():.1f} / 5.0")

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(distribuicao_idade(df_f), use_container_width=True)
with col2:
    genero = df_f["Genero"].value_counts().reset_index()
    genero.columns = ["Genero", "Pedidos"]
    fig_genero = px.pie(genero, names="Genero", values="Pedidos", template="plotly_dark",
                         title="Pedidos por Gênero", hole=0.45)
    st.plotly_chart(fig_genero, use_container_width=True)

st.plotly_chart(forma_pagamento(df_f), use_container_width=True)

st.divider()
st.subheader("🏆 Top 15 Clientes por Valor Gasto")
top_clientes = (df_f.groupby("Cliente", as_index=False)
                 .agg(Total_Gasto=("Valor_Total", "sum"), Pedidos=("ID_Venda", "nunique"))
                 .sort_values("Total_Gasto", ascending=False).head(15))
top_clientes["Total_Gasto"] = top_clientes["Total_Gasto"].apply(format_currency)
st.dataframe(top_clientes, use_container_width=True)
