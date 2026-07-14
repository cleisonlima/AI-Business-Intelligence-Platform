import io
import streamlit as st
import pandas as pd
from utils.helpers import load_data, apply_sidebar_filters, format_currency

st.set_page_config(page_title="Relatórios", page_icon="📄", layout="wide")
st.title("📄 Relatórios e Exportação")

df = load_data()
if df.empty:
    st.error("Dataset não encontrado. Execute `python datasets/gerar_dataset.py`.")
    st.stop()

df_f = apply_sidebar_filters(df)
if df_f.empty:
    st.warning("Nenhum dado para os filtros selecionados.")
    st.stop()

st.subheader("Resumo do período filtrado")
resumo = pd.DataFrame({
    "Indicador": ["Receita Total", "Lucro Estimado", "Pedidos", "Ticket Médio", "Clientes Únicos", "Satisfação Média"],
    "Valor": [
        format_currency(df_f["Valor_Total"].sum()),
        format_currency(df_f["Lucro_Estimado"].sum()),
        f"{df_f['ID_Venda'].nunique():,}".replace(",", "."),
        format_currency(df_f["Valor_Total"].mean()),
        df_f["Cliente"].nunique(),
        f"{df_f['Satisfacao_Cliente'].mean():.2f} / 5.0",
    ],
})
st.table(resumo)

st.divider()
st.subheader("📥 Exportar dados filtrados")

col1, col2 = st.columns(2)

with col1:
    csv_bytes = df_f.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "⬇️ Baixar CSV",
        data=csv_bytes,
        file_name="vendas_filtradas.csv",
        mime="text/csv",
        use_container_width=True,
    )

with col2:
    try:
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_f.to_excel(writer, index=False, sheet_name="Vendas")
            resumo.to_excel(writer, index=False, sheet_name="Resumo")
        st.download_button(
            "⬇️ Baixar Excel",
            data=buffer.getvalue(),
            file_name="relatorio_vendas.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
    except ImportError:
        st.warning("Instale `openpyxl` (`pip install openpyxl`) para habilitar a exportação em Excel.")

st.divider()
st.subheader("📋 Dados detalhados")
st.dataframe(df_f, use_container_width=True)
