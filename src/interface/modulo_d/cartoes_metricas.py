"""
Cartões Superiores de Métricas — Módulo D.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import streamlit as st


def renderizar_cartoes_metricas(resultado_d):

    d5 = resultado_d["d5"]
    d6 = resultado_d["d6"]

    ordem_valida = d5["ordem_parcial_valida"]

    equivalencia_valida = (
        d6["equivalencia_valida"]
        and d6["correspondencia_b0"]
    )

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    col1.metric(
        "Pontos |V|",
        len(d5["vertices"]),
        "Nterm016",
        delta_color="off",
    )

    col2.metric(
        "Relação |R|",
        d5["num_pares_relacao"],
        "Relações diretas",
        delta_color="off",
    )

    col3.metric(
        "Fecho |R⁺|",
        d5["num_pares_fecho"],
        f"{d5['num_pares_indiretos']} indiretos",
        delta_color="off",
    )

    col4.metric(
        "Ordem parcial",
        "OK" if ordem_valida else "Falha",
        "Validação D5",
        delta_color="off",
    )

    col5.metric(
        "Incomparáveis",
        d5["num_pares_incomparaveis"],
        (
            "Ordem não total"
            if not d5["ordem_total"]
            else "Ordem total"
        ),
        delta_color="off",
    )

    col6.metric(
        "Equivalência D6",
        "OK" if equivalencia_valida else "Falha",
        "Nterm128 / B0",
        delta_color="off",
    )