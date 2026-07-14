"""Funções de geração de gráficos Plotly reutilizados pelo dashboard."""
import plotly.express as px
import pandas as pd

TEMPLATE = "plotly_dark"
COLOR_SEQUENCE = px.colors.sequential.Tealgrn


def evolucao_vendas(df: pd.DataFrame):
    vendas = df.groupby("AnoMes", as_index=False)["Valor_Total"].sum().sort_values("AnoMes")
    fig = px.line(vendas, x="AnoMes", y="Valor_Total", markers=True,
                   template=TEMPLATE, title="Evolução da Receita por Mês")
    fig.update_traces(line_color="#2dd4bf")
    fig.update_layout(xaxis_title="Mês", yaxis_title="Receita (R$)")
    return fig


def faturamento_por_categoria(df: pd.DataFrame):
    dados = df.groupby("Categoria", as_index=False)["Valor_Total"].sum().sort_values("Valor_Total", ascending=False)
    fig = px.bar(dados, x="Categoria", y="Valor_Total", template=TEMPLATE,
                 title="Faturamento por Categoria", color="Valor_Total",
                 color_continuous_scale=COLOR_SEQUENCE)
    fig.update_layout(showlegend=False)
    return fig


def participacao_canal(df: pd.DataFrame):
    dados = df["Canal_Venda"].value_counts().reset_index()
    dados.columns = ["Canal_Venda", "Pedidos"]
    fig = px.pie(dados, names="Canal_Venda", values="Pedidos", template=TEMPLATE,
                 title="Participação por Canal de Venda", hole=0.45)
    return fig


def top_produtos(df: pd.DataFrame, n: int = 10):
    dados = (df.groupby("Produto", as_index=False)["Valor_Total"].sum()
             .sort_values("Valor_Total", ascending=False).head(n))
    fig = px.bar(dados, x="Valor_Total", y="Produto", orientation="h", template=TEMPLATE,
                 title=f"Top {n} Produtos por Faturamento", color="Valor_Total",
                 color_continuous_scale=COLOR_SEQUENCE)
    fig.update_layout(yaxis={"categoryorder": "total ascending"}, showlegend=False)
    return fig


def receita_por_estado(df: pd.DataFrame):
    dados = df.groupby("Estado", as_index=False)["Valor_Total"].sum().sort_values("Valor_Total", ascending=False)
    fig = px.bar(dados, x="Estado", y="Valor_Total", template=TEMPLATE,
                 title="Receita por Estado", color="Valor_Total", color_continuous_scale=COLOR_SEQUENCE)
    fig.update_layout(showlegend=False)
    return fig


def receita_por_regiao_treemap(df: pd.DataFrame):
    dados = df.groupby(["Regiao", "Estado"], as_index=False)["Valor_Total"].sum()
    fig = px.treemap(dados, path=["Regiao", "Estado"], values="Valor_Total", template=TEMPLATE,
                      title="Receita por Região e Estado", color="Valor_Total",
                      color_continuous_scale=COLOR_SEQUENCE)
    return fig


def forma_pagamento(df: pd.DataFrame):
    dados = df["Forma_Pagamento"].value_counts().reset_index()
    dados.columns = ["Forma_Pagamento", "Pedidos"]
    fig = px.pie(dados, names="Forma_Pagamento", values="Pedidos", template=TEMPLATE,
                 title="Formas de Pagamento", hole=0.45)
    return fig


def distribuicao_idade(df: pd.DataFrame):
    fig = px.histogram(df, x="Idade_Cliente", nbins=20, template=TEMPLATE,
                        title="Distribuição de Idade dos Clientes", color_discrete_sequence=["#2dd4bf"])
    return fig


def satisfacao_por_categoria(df: pd.DataFrame):
    dados = df.groupby("Categoria", as_index=False)["Satisfacao_Cliente"].mean().sort_values("Satisfacao_Cliente")
    fig = px.bar(dados, x="Satisfacao_Cliente", y="Categoria", orientation="h", template=TEMPLATE,
                 title="Satisfação Média por Categoria", range_x=[0, 5],
                 color="Satisfacao_Cliente", color_continuous_scale=COLOR_SEQUENCE)
    fig.update_layout(showlegend=False)
    return fig


def curva_abc(df: pd.DataFrame):
    dados = df.groupby("Produto", as_index=False)["Valor_Total"].sum().sort_values("Valor_Total", ascending=False)
    dados["Acumulado"] = dados["Valor_Total"].cumsum()
    dados["Pct_Acumulado"] = 100 * dados["Acumulado"] / dados["Valor_Total"].sum()

    def classifica(pct):
        if pct <= 80:
            return "A"
        elif pct <= 95:
            return "B"
        return "C"

    dados["Classe"] = dados["Pct_Acumulado"].apply(classifica)
    fig = px.bar(dados, x="Produto", y="Valor_Total", color="Classe", template=TEMPLATE,
                 title="Curva ABC de Produtos",
                 color_discrete_map={"A": "#2dd4bf", "B": "#facc15", "C": "#f87171"})
    fig.update_xaxes(showticklabels=False)
    return fig, dados
