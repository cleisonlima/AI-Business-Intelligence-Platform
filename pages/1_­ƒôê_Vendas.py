import streamlit as st
import plotly.express as px
from utils.helpers import load_data, apply_sidebar_filters, kpi_row, format_currency

st.set_page_config(page_title="Vendas", page_icon="📈", layout="wide")
st.title("📈 Análise de Vendas")

df = load_data()
if df.empty:
    st.error("Dataset não encontrado. Execute `python datasets/gerar_dataset.py`.")
    st.stop()

df_f = apply_sidebar_filters(df)
if df_f.empty:
    st.warning("Nenhum dado para os filtros selecionados.")
    st.stop()

kpi_row(df_f)
st.divider()

# Evolução diária
diario = df_f.groupby(df_f["Data_Venda"].dt.date, as_index=False)["Valor_Total"].sum()
fig_diario = px.line(diario, x="Data_Venda", y="Valor_Total", template="plotly_dark",
                      title="Receita Diária")
fig_diario.update_traces(line_color="#2dd4bf")
st.plotly_chart(fig_diario, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    mensal = df_f.groupby("Mes", as_index=False)["Valor_Total"].sum()
    fig_mes = px.bar(mensal, x="Mes", y="Valor_Total", template="plotly_dark",
                      title="Sazonalidade — Receita por Mês do Ano")
    st.plotly_chart(fig_mes, use_container_width=True)

with col2:
    canal = df_f.groupby("Canal_Venda", as_index=False)["Valor_Total"].sum().sort_values("Valor_Total", ascending=False)
    fig_canal = px.bar(canal, x="Canal_Venda", y="Valor_Total", template="plotly_dark",
                        title="Receita por Canal de Venda", color="Valor_Total",
                        color_continuous_scale=px.colors.sequential.Tealgrn)
    fig_canal.update_layout(showlegend=False)
    st.plotly_chart(fig_canal, use_container_width=True)

st.divider()
st.subheader("Crescimento mês a mês")
mensal_periodo = df_f.groupby("AnoMes", as_index=False)["Valor_Total"].sum().sort_values("AnoMes")
mensal_periodo["Crescimento_%"] = mensal_periodo["Valor_Total"].pct_change().fillna(0) * 100
st.dataframe(
    mensal_periodo.rename(columns={"AnoMes": "Mês", "Valor_Total": "Receita"}).style.format(
        {"Receita": format_currency, "Crescimento_%": "{:.1f}%"}
    ),
    use_container_width=True,
)
