"""
Barra Lateral — Módulo D.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import streamlit as st

from src.modulo_a.modulo_a_vtk import (
    ARQUIVOS_MODELOS_VTK,
    resolver_pasta_modelos,
)


def renderizar_barra_lateral_modulo_d():

    with st.sidebar:

        st.header("⚙️ Fonte de Dados VTK")

        pasta_informada = st.text_input(
            "Pasta dos modelos VTK:",
            value="dados_modelos3D/",
            key="d_pasta_modelos",
        )

        pasta = resolver_pasta_modelos(
            pasta_informada
        )

        st.caption(
            f"📂 Diretório localizado: `{pasta.as_posix()}`"
        )

        ausentes = [
            nome
            for nome in ARQUIVOS_MODELOS_VTK
            if not (pasta / nome).is_file()
        ]

        if ausentes:
            st.error(
                "Modelos ausentes: "
                + ", ".join(ausentes)
            )
            st.stop()

        st.success("6 modelos VTK disponíveis.")

        st.divider()

        st.header("🎨 Renderizador 3D")

        st.caption("Modelo fixo do requisito D5:")

        st.code("tree3D_Nterm016.vtk")

        ponto_id = st.selectbox(
            "Ponto de referência:",
            options=list(range(32)),
            index=1,
            key="d_ponto_referencia",
            help=(
                "Consulta os ancestrais, descendentes "
                "e incomparáveis do ponto."
            ),
        )

        espessura = st.checkbox(
            "Espessura proporcional ao raio",
            value=True,
            key="d_espessura",
        )

        fator = st.slider(
            "Escala visual de espessura",
            min_value=0.5,
            max_value=3.0,
            value=1.0,
            step=0.1,
            key="d_fator_espessura",
        )

        mostrar_ids = st.checkbox(
            "Mostrar identificadores dos pontos",
            value=True,
            key="d_mostrar_ids",
        )

        mostrar_incomparaveis = st.checkbox(
            "Mostrar pontos incomparáveis e demais segmentos",
            value=True,
            key="d_mostrar_incomparaveis",
        )

        st.divider()

        st.header("📚 Modelos de referência")

        st.markdown(
            "**D1–D4:** seis modelos disponíveis.\n\n"
            "**D5:** Nterm016.\n\n"
            "**D6:** Nterm128."
        )

    return {
        "pasta_modelos": str(pasta),
        "ponto_id": ponto_id,
        "espessura_proporcional": espessura,
        "fator_espessura": fator,
        "mostrar_ids": mostrar_ids,
        "mostrar_incomparaveis": mostrar_incomparaveis,
    }