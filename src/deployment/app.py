"""Aplicação Streamlit de exemplo.

Execute com `uv run invoke app` ou `uv run streamlit run src/deployment/app.py`.
"""

import streamlit as st


def main() -> None:
    """Ponto de entrada da aplicação."""
    st.set_page_config(page_title="Projeto Modelo Colégio Praticus", layout="wide")
    st.title("Projeto Modelo Colégio Praticus")
    st.write("Dashboard em construção — aguardando a etapa de Implantação (CRISP-DM).")


if __name__ == "__main__":
    main()
