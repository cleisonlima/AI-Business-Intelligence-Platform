"""Funções utilitárias de carregamento e preparação de dados."""
import os
import pandas as pd
import streamlit as st

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "datasets", "vendas_ecommerce.csv")


@st.cache_data
def load_data(path: str = DATA_PATH) -> pd.DataFrame:
    """Carrega e trata o dataset de vendas."""
    if not os.path.exists(path):
        return pd.DataFrame()

    df = pd.read_csv(path)
    df["Data_Venda"] = pd.to_datetime(df["Data_Venda"], errors="coerce")
    df = df.dropna(subset=["Data_Venda"])
    df["Ano"] = df["Data_Venda"].dt.year
    df["Mes"] = df["Data_Venda"].dt.month
    df["AnoMes"] = df["Data_Venda"].dt.to_period("M").astype(str)
    df["Lucro_Estimado"] = df["Valor_Total"] * 0.28  # margem estimada de 28%
    return df


def apply_sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Renderiza filtros padrão na sidebar e devolve o dataframe filtrado."""
    st.sidebar.header("🔎 Filtros")

    if df.empty:
        return df

    min_date, max_date = df["Data_Venda"].min().date(), df["Data_Venda"].max().date()
    periodo = st.sidebar.date_input("Período", value=(min_date, max_date),
                                     min_value=min_date, max_value=max_date)

    regioes = st.sidebar.multiselect("Região", sorted(df["Regiao"].unique()),
                                      default=sorted(df["Regiao"].unique()))
    categorias = st.sidebar.multiselect("Categoria", sorted(df["Categoria"].unique()),
                                         default=sorted(df["Categoria"].unique()))
    canais = st.sidebar.multiselect("Canal de Venda", sorted(df["Canal_Venda"].unique()),
                                     default=sorted(df["Canal_Venda"].unique()))

    df_f = df.copy()
    if isinstance(periodo, tuple) and len(periodo) == 2:
        df_f = df_f[(df_f["Data_Venda"].dt.date >= periodo[0]) & (df_f["Data_Venda"].dt.date <= periodo[1])]
    df_f = df_f[df_f["Regiao"].isin(regioes)]
    df_f = df_f[df_f["Categoria"].isin(categorias)]
    df_f = df_f[df_f["Canal_Venda"].isin(canais)]

    return df_f


def format_currency(value: float) -> str:
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def kpi_row(df: pd.DataFrame):
    """Renderiza a linha padrão de KPIs em cards."""
    col1, col2, col3, col4, col5 = st.columns(5)

    receita = df["Valor_Total"].sum()
    lucro = df["Lucro_Estimado"].sum()
    pedidos = df["ID_Venda"].nunique()
    ticket = df["Valor_Total"].mean() if pedidos else 0
    satisfacao = df["Satisfacao_Cliente"].mean() if pedidos else 0

    col1.metric("💰 Receita Total", format_currency(receita))
    col2.metric("📈 Lucro Estimado", format_currency(lucro))
    col3.metric("📦 Pedidos", f"{pedidos:,}".replace(",", "."))
    col4.metric("🛒 Ticket Médio", format_currency(ticket))
    col5.metric("⭐ Satisfação Média", f"{satisfacao:.1f} / 5.0")
