"""
Ponto de Entrada Principal da Interface Gráfica — CCO Explorer.
Disciplina: BCC102 — Matemática Discreta II (UFOP)

Orquestra a navegação entre os cinco módulos do Trabalho Prático (A, B, C, D e E),
mantendo cada módulo e suas respectivas abas organizados em `src/interface/`.
"""

from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="CCO Explorer — Matemática Discreta II (UFOP)",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

paginas = {
    "Módulos do CCO Explorer": [
        st.Page(
            "src/interface/modulo_a/pagina_modulo_a.py",
            title="Módulo A — Modelagem e Geometria 3D",
            icon=":material/account_tree:",
            url_path="modulo_a",
            default=True,
        ),
        st.Page(
            "src/interface/modulo_b/pagina_modulo_b.py",
            title="Módulo B — Teoria dos Números",
            icon=":material/tag:",
            url_path="modulo_b",
        ),
        st.Page(
            "src/interface/modulo_c/pagina_modulo_c.py",
            title="Módulo C — Contagem e Recorrências",
            icon=":material/functions:",
            url_path="modulo_c",
        ),
        st.Page(
            "src/interface/modulo_d/pagina_modulo_d.py",
            title="Módulo D — Relações e Propriedades",
            icon=":material/hub:",
            url_path="modulo_d",
        ),
        st.Page(
            "src/interface/modulo_e/pagina_modulo_e.py",
            title="Módulo E — Integração e Resumo",
            icon=":material/assignment_turned_in:",
            url_path="modulo_e",
        ),
    ]
}

navegacao = st.navigation(paginas, position="sidebar")
navegacao.run()