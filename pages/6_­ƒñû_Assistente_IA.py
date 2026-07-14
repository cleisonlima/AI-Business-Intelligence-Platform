import streamlit as st
from utils.helpers import load_data, apply_sidebar_filters
from ai.chatbot import responder_local, responder_llm, llm_disponivel

st.set_page_config(page_title="Assistente IA", page_icon="🤖", layout="wide")
st.title("🤖 Assistente de IA sobre os Dados")

df = load_data()
if df.empty:
    st.error("Dataset não encontrado. Execute `python datasets/gerar_dataset.py`.")
    st.stop()

df_f = apply_sidebar_filters(df)
if df_f.empty:
    st.warning("Nenhum dado para os filtros selecionados.")
    st.stop()

modo_llm = llm_disponivel()
if modo_llm:
    st.success("🔑 Chave de API detectada — modo LLM ativado (respostas mais livres).")
else:
    st.info(
        "ℹ️ Rodando em **modo local** (sem custo, sem chave de API). "
        "Para respostas totalmente livres com um LLM, adicione `OPENAI_API_KEY` em "
        "`.streamlit/secrets.toml` — veja o README."
    )

st.caption("Exemplos: *'qual região vende mais?'* · *'qual produto é mais rentável?'* · *'como está a satisfação dos clientes?'*")

if "historico_chat" not in st.session_state:
    st.session_state.historico_chat = []

for autor, mensagem in st.session_state.historico_chat:
    with st.chat_message(autor):
        st.markdown(mensagem)

pergunta = st.chat_input("Pergunte algo sobre os dados de vendas...")

if pergunta:
    st.session_state.historico_chat.append(("user", pergunta))
    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        with st.spinner("Analisando os dados..."):
            if modo_llm:
                resposta = responder_llm(pergunta, df_f)
            else:
                resposta = responder_local(pergunta, df_f)
            st.markdown(resposta)

    st.session_state.historico_chat.append(("assistant", resposta))
