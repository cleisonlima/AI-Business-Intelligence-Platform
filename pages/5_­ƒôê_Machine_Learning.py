import streamlit as st
import pandas as pd
import plotly.express as px
from utils.helpers import load_data, apply_sidebar_filters, format_currency
from machine_learning.previsao import preparar_serie_mensal, treinar_modelo, prever_proximos_meses

st.set_page_config(page_title="Machine Learning", page_icon="📈", layout="wide")
st.title("📈 Previsão de Vendas com Machine Learning")
st.caption("Modelo treinado sobre a receita mensal para projetar os próximos meses.")

df = load_data()
if df.empty:
    st.error("Dataset não encontrado. Execute `python datasets/gerar_dataset.py`.")
    st.stop()

df_f = apply_sidebar_filters(df)
if df_f.empty:
    st.warning("Nenhum dado para os filtros selecionados.")
    st.stop()

mensal = preparar_serie_mensal(df_f)

col_a, col_b = st.columns(2)
with col_a:
    modelo_escolhido = st.selectbox("Algoritmo", ["Random Forest", "Regressão Linear"])
with col_b:
    n_meses = st.slider("Meses a prever", 1, 6, 3)

reg, metricas = treinar_modelo(mensal, modelo_escolhido)

if reg is None:
    st.warning(metricas.get("aviso", "Não foi possível treinar o modelo com os filtros atuais."))
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("MAE", format_currency(metricas["MAE"]))
c2.metric("RMSE", format_currency(metricas["RMSE"]))
c3.metric("R²", f"{metricas['R2']:.2f}" if pd.notna(metricas["R2"]) else "N/A")

previsao = prever_proximos_meses(reg, mensal, n_meses)

historico = mensal[["AnoMes", "Valor_Total"]].copy()
historico["Tipo"] = "Histórico"
comparativo = pd.concat([historico, previsao[["AnoMes", "Valor_Total", "Tipo"]]], ignore_index=True)

fig = px.line(comparativo, x="AnoMes", y="Valor_Total", color="Tipo", markers=True,
              template="plotly_dark", title="Receita Histórica x Previsão",
              color_discrete_map={"Histórico": "#2dd4bf", "Previsão": "#facc15"})
st.plotly_chart(fig, use_container_width=True)

st.subheader("📋 Valores Projetados")
tabela = previsao[["AnoMes", "Valor_Total"]].rename(columns={"AnoMes": "Mês", "Valor_Total": "Receita Prevista"})
st.dataframe(tabela.style.format({"Receita Prevista": format_currency}), use_container_width=True)

st.info(
    "⚠️ Este modelo utiliza apenas a série temporal agregada (índice de tempo e mês do ano) "
    "como variáveis preditoras — é um ponto de partida didático. Em produção, vale incluir "
    "sazonalidade por categoria, campanhas de marketing, preço e estoque como variáveis adicionais."
)
