"""
Assistente de IA sobre os dados de vendas.

Funciona em dois modos:
1. Modo local (padrão, sem custo, sem chave de API): responde perguntas
   frequentes analisando o dataframe diretamente com Pandas.
2. Modo LLM (opcional): se uma chave da OpenAI for configurada em
   st.secrets["OPENAI_API_KEY"] ou na variável de ambiente OPENAI_API_KEY,
   as perguntas livres são enviadas para o modelo com o resumo dos dados
   como contexto (RAG simplificado).
"""
import os
import pandas as pd

from utils.helpers import format_currency


def _resumo_contexto(df: pd.DataFrame) -> str:
    """Gera um resumo textual compacto do dataframe para servir de contexto ao LLM."""
    receita = df["Valor_Total"].sum()
    top_regiao = df.groupby("Regiao")["Valor_Total"].sum().idxmax()
    top_produto = df.groupby("Produto")["Valor_Total"].sum().idxmax()
    top_categoria = df.groupby("Categoria")["Valor_Total"].sum().idxmax()
    satisfacao = df["Satisfacao_Cliente"].mean()

    return (
        f"Receita total: {format_currency(receita)}. "
        f"Região com maior receita: {top_regiao}. "
        f"Produto mais vendido em valor: {top_produto}. "
        f"Categoria líder: {top_categoria}. "
        f"Satisfação média dos clientes: {satisfacao:.2f} de 5."
    )


def responder_local(pergunta: str, df: pd.DataFrame) -> str:
    """Responde perguntas comuns analisando o dataframe diretamente (sem custo de API)."""
    p = pergunta.lower()

    if df.empty:
        return "Não há dados carregados para analisar."

    if "região" in p and ("mais" in p or "maior" in p) and "receita" in p or "vende mais" in p:
        s = df.groupby("Regiao")["Valor_Total"].sum().sort_values(ascending=False)
        return f"A região **{s.index[0]}** lidera com {format_currency(s.iloc[0])} em receita."

    if "produto" in p and ("mais vendido" in p or "mais vend" in p or "mais rent" in p or "campeão" in p):
        s = df.groupby("Produto")["Valor_Total"].sum().sort_values(ascending=False)
        return f"O produto com maior faturamento é **{s.index[0]}**, somando {format_currency(s.iloc[0])}."

    if "categoria" in p and ("mais" in p or "maior" in p or "cresc" in p):
        s = df.groupby("Categoria")["Valor_Total"].sum().sort_values(ascending=False)
        return f"A categoria **{s.index[0]}** tem o maior faturamento: {format_currency(s.iloc[0])}."

    if "queda" in p or "pior" in p or "menos vend" in p:
        s = df.groupby("Produto")["Valor_Total"].sum().sort_values()
        return f"O produto com menor faturamento é **{s.index[0]}**, com {format_currency(s.iloc[0])}. Pode ser candidato à descontinuação ou promoção."

    if "satisfação" in p or "satisfeitos" in p or "avaliação" in p:
        media = df["Satisfacao_Cliente"].mean()
        pior_cat = df.groupby("Categoria")["Satisfacao_Cliente"].mean().sort_values().index[0]
        return f"A satisfação média é **{media:.2f} de 5**. A categoria com menor satisfação é **{pior_cat}**, um bom ponto de atenção."

    if "ticket" in p:
        ticket = df["Valor_Total"].mean()
        return f"O ticket médio é **{format_currency(ticket)}**."

    if "receita total" in p or "faturamento total" in p or "quanto vendeu" in p:
        return f"A receita total no período filtrado é **{format_currency(df['Valor_Total'].sum())}**."

    if "canal" in p:
        s = df.groupby("Canal_Venda")["Valor_Total"].sum().sort_values(ascending=False)
        return f"O canal com maior receita é **{s.index[0]}**, com {format_currency(s.iloc[0])}."

    if "cliente" in p and ("mais gast" in p or "top" in p or "vip" in p):
        s = df.groupby("Cliente")["Valor_Total"].sum().sort_values(ascending=False)
        return f"O cliente que mais gastou é **{s.index[0]}**, com {format_currency(s.iloc[0])} em compras."

    if "investir" in p or "investimento" in p:
        s = df.groupby("Categoria")["Valor_Total"].sum().sort_values(ascending=False)
        return (f"Com base no faturamento, a categoria **{s.index[0]}** concentra a maior receita e é a "
                "candidata natural para reforço de investimento em estoque e marketing.")

    # fallback: resumo geral
    return (
        "Não encontrei uma resposta direta e específica para essa pergunta no modo local. "
        "Aqui está um resumo geral dos dados filtrados:\n\n" + _resumo_contexto(df) +
        "\n\n💡 Dica: tente perguntas como *'qual região vende mais?'*, *'qual produto é mais rentável?'* "
        "ou *'qual a satisfação média dos clientes?'*. Para perguntas totalmente livres, configure uma "
        "chave de API da OpenAI (veja o README) para habilitar o modo com LLM."
    )


def llm_disponivel() -> bool:
    try:
        import streamlit as st
        if "OPENAI_API_KEY" in st.secrets:
            return True
    except Exception:
        pass
    return bool(os.environ.get("OPENAI_API_KEY"))


def responder_llm(pergunta: str, df: pd.DataFrame) -> str:
    """Responde usando a API da OpenAI, com o resumo dos dados como contexto (RAG simplificado)."""
    try:
        from openai import OpenAI
    except ImportError:
        return "O pacote `openai` não está instalado. Rode `pip install openai` ou use o modo local."

    api_key = None
    try:
        import streamlit as st
        api_key = st.secrets.get("OPENAI_API_KEY")
    except Exception:
        pass
    api_key = api_key or os.environ.get("OPENAI_API_KEY")

    client = OpenAI(api_key=api_key)
    contexto = _resumo_contexto(df)

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": (
                "Você é um analista de BI. Responda de forma objetiva, em português, "
                "usando apenas o contexto de dados fornecido. Se não souber, diga que não há dados suficientes."
            )},
            {"role": "user", "content": f"Contexto dos dados: {contexto}\n\nPergunta: {pergunta}"},
        ],
        max_tokens=300,
    )
    return resposta.choices[0].message.content
