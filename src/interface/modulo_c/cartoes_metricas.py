"""
Cartões Superiores de Métricas — Módulo C.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from typing import Any

import streamlit as st


def renderizar_cartoes_metricas(
    resultado_c: dict[str, Any],
) -> None:
    """
    Apresenta as principais métricas de contagem
    e validação matemática do Módulo C.
    """

    estruturais = resultado_c["c11_relacoes_estruturais"]
    inclusao = resultado_c["c14_inclusao_exclusao"]

    estrutura_valida = all(
        linha["todas_confirmadas"]
        for linha in estruturais
    )

    inclusao_valida = inclusao[
        "inclusao_exclusao_confirmada"
    ]

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    with col1:
        st.metric(
            "Modelos analisados",
            len(estruturais),
            "Modelos VTK",
            delta_color="off",
        )

    with col2:
        st.metric(
            "Segmentos |E|",
            inclusao["total_segmentos"],
            "Modelo Nterm128",
            delta_color="off",
        )

    with col3:
        st.metric(
            "Validação C1.1",
            "OK" if estrutura_valida else "Falha",
            "Relações estruturais",
            delta_color=(
                "normal" if estrutura_valida else "inverse"
            ),
        )

    with col4:
        st.metric(
            "Conjunto |A|",
            inclusao["cardinalidade_A"],
            "Raio ≥ mediana",
            delta_color="off",
        )

    with col5:
        st.metric(
            "Conjunto |B|",
            inclusao["cardinalidade_B"],
            "Comprimento ≥ mediana",
            delta_color="off",
        )

    with col6:
        st.metric(
            "Validação C1.4",
            "OK" if inclusao_valida else "Falha",
            "Inclusão–Exclusão",
            delta_color=(
                "normal" if inclusao_valida else "inverse"
            ),
        )