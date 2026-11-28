"""
Barra Lateral — Módulo C.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from typing import Any

import streamlit as st

from src.modulo_a.modulo_a_vtk import (
    ARQUIVOS_MODELOS_VTK,
    resolver_pasta_modelos,
)


def renderizar_barra_lateral_modulo_c() -> dict[str, Any]:
    """
    Renderiza os controles de fonte de dados VTK
    e as opções do renderizador 3D do Módulo C.
    """

    with st.sidebar:

        st.header("⚙️ Fonte de Dados VTK")

        pasta_informada = st.text_input(
            "Pasta dos modelos VTK:",
            value="dados_modelos3D/",
            key="c_pasta_modelos",
            help="Pasta contendo os seis modelos VTK.",
        )

        pasta_resolvida = resolver_pasta_modelos(
            pasta_informada
        )

        st.caption(
            f"📂 Diretório localizado: "
            f"`{pasta_resolvida.as_posix()}`"
        )

        arquivos_ausentes = [
            nome
            for nome in ARQUIVOS_MODELOS_VTK
            if not (pasta_resolvida / nome).is_file()
        ]

        if arquivos_ausentes:
            st.error(
                "Modelos ausentes: "
                + ", ".join(arquivos_ausentes)
            )
            st.stop()

        st.success("6 modelos VTK disponíveis.")

        st.caption("Modelo ativo no renderizador 3D:")

        st.code("tree3D_Nterm128.vtk")

        st.caption(
            "Modelo definido pelo requisito C1.4."
        )

        st.divider()

        st.header("🎨 Opções do Renderizador 3D")

        conjunto_destaque = st.selectbox(
            "Conjunto a destacar:",
            options=[
                "Todos os conjuntos",
                "Conjunto A",
                "Conjunto B",
                "Somente A",
                "Somente B",
                "Interseção A ∩ B",
                "União A ∪ B",
                "Fora da união",
            ],
            key="c_conjunto_destaque",
        )

        espessura_proporcional = st.checkbox(
            "Espessura proporcional ao raio",
            value=True,
            key="c_espessura_proporcional",
        )

        fator_espessura = st.slider(
            "Escala visual de espessura",
            min_value=0.5,
            max_value=3.0,
            value=1.0,
            step=0.1,
            key="c_fator_espessura",
        )

        mostrar_pontos_medios = st.checkbox(
            "Mostrar pontos médios",
            value=True,
            key="c_mostrar_pontos_medios",
        )

        mostrar_entrada = st.checkbox(
            "Mostrar ponto de entrada",
            value=True,
            key="c_mostrar_entrada",
        )

    return {
        "pasta_modelos": str(pasta_resolvida),
        "conjunto_destaque": conjunto_destaque,
        "espessura_proporcional": espessura_proporcional,
        "fator_espessura": fator_espessura,
        "mostrar_pontos_medios": mostrar_pontos_medios,
        "mostrar_entrada": mostrar_entrada,
    }