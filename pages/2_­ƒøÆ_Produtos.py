import streamlit as st
from utils.helpers import load_data, apply_sidebar_filters, format_currency
from utils.charts import top_produtos, curva_abc, satisfacao_por_categoria

st.set_page_config(page_title="Produtos", page_icon="🛒", layout="wide")
st.title("🛒 Análise de Produtos")

df = load_data()
if df.empty:
    st.error("Dataset não encontrado. Execute `python datasets/gerar_dataset.py`.")
    st.stop()

df_f = apply_sidebar_filters(df)
if df_f.empty:
    st.warning("Nenhum dado para os filtros selecionados.")
    st.stop()

n_top = st.slider("Quantidade de produtos no ranking", 5, 20, 10)
st.plotly_chart(top_produtos(df_f, n_top), use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(satisfacao_por_categoria(df_f), use_container_width=True)
with col2:
    piores = (df_f.groupby("Produto", as_index=False)["Valor_Total"].sum()
              .sort_values("Valor_Total").head(10))
    st.subheader("⚠️ Produtos com menor faturamento")
    st.dataframe(piores.rename(columns={"Valor_Total": "Faturamento"}).style.format({"Faturamento": format_currency}),
                 use_container_width=True)

st.divider()
st.subheader("📊 Curva ABC de Produtos")
st.caption("Classe A: até 80% da receita acumulada · Classe B: até 95% · Classe C: restante (cauda longa)")
fig_abc, dados_abc = curva_abc(df_f)
st.plotly_chart(fig_abc, use_container_width=True)

resumo_classe = dados_abc.groupby("Classe").agg(
    Produtos=("Produto", "count"), Receita=("Valor_Total", "sum")
).reset_index()
resumo_classe["Receita"] = resumo_classe["Receita"].apply(format_currency)
st.dataframe(resumo_classe, use_container_width=True)
