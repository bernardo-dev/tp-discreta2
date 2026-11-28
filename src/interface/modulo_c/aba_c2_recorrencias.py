"""
Aba C2 — Relações de Recorrência.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import pandas as pd
import streamlit as st
from typing import Any

def renderizar_aba_c2(
    resultado: dict[str, Any],
) -> None:

    st.subheader(
        "C2 — Relações de Recorrência e Validação"
    )

    tabela = pd.DataFrame(
        resultado["c2_recorrencias"]
    )

    # ==========================================================================
    # C2.1 — Relação de Recorrência
    # ==========================================================================

    st.markdown("### C2.1 — Relação de recorrência")

    st.latex(r"N_{\mathrm{term}}=16\cdot2^k")

    st.dataframe(
        tabela[["k", "Nterm", "V", "E", "B", "T"]],
        hide_index=True,
        width="stretch",
    )

    st.markdown(
        "Observando a sequência de quantidades de "
        "segmentos, estabelecemos a recorrência:"
    )

    st.latex(r"e_k=2e_{k-1}+1,\quad k\geq1")
    st.latex(r"e_0=31")

    st.line_chart(
        tabela,
        x="k",
        y=["E", "T", "B"],
    )

    st.divider()

    # ==========================================================================
    # C2.2 — Resolução por Iteração
    # ==========================================================================

    st.markdown("### C2.2 — Resolução por iteração")

    st.latex(r"e_k=2e_{k-1}+1")

    st.latex(
        r"e_k=2(2e_{k-2}+1)+1"
    )

    st.latex(
        r"e_k=2^2e_{k-2}+2+1"
    )

    st.latex(
        r"e_k=2^ke_0+\sum_{j=0}^{k-1}2^j"
    )

    st.latex(
        r"e_k=31\cdot2^k+(2^k-1)"
    )

    st.latex(
        r"\boxed{e_k=32\cdot2^k-1}"
    )

    st.divider()

    # ==========================================================================
    # C2.3 — Equação Característica
    # ==========================================================================

    st.markdown(
        "### C2.3 — Equação característica"
    )

    st.markdown(
        "**Recorrência linear não homogênea:**"
    )

    st.latex(r"e_k-2e_{k-1}=1")

    st.markdown("**Solução homogênea:**")

    st.latex(r"r-2=0\Rightarrow r=2")
    st.latex(r"e_k^{(h)}=C\cdot2^k")

    st.markdown("**Solução particular constante:**")

    st.latex(r"p-2p=1\Rightarrow p=-1")

    st.markdown("**Solução geral e condição inicial:**")

    st.latex(r"e_k=C\cdot2^k-1")
    st.latex(r"31=C-1\Rightarrow C=32")
    st.latex(r"\boxed{e_k=32\cdot2^k-1}")

    st.markdown("#### Comparação com os modelos reais")

    st.dataframe(
        tabela[[
            "k",
            "modelo",
            "E",
            "e_recorrencia",
            "e_iteracao",
            "e_caracteristica",
            "segmentos_confirmados",
        ]],
        hide_index=True,
        width="stretch",
    )

    if tabela["segmentos_confirmados"].all():
        st.success(
            "Os dois métodos reproduzem os valores "
            "reais dos seis modelos VTK."
        )
    else:
        st.error("Foram encontradas divergências.")

    st.divider()

    # ==========================================================================
    # C2.4 — Segunda Relação
    # ==========================================================================

    st.markdown(
        "### C2.4 — Recorrência de bifurcações"
    )

    st.latex(r"T_k=2T_{k-1}")
    st.latex(r"B_k=T_k-1")

    st.latex(
        r"B_k=2T_{k-1}-1"
    )

    st.latex(
        r"B_k=2(B_{k-1}+1)-1"
    )

    st.latex(
        r"\boxed{B_k=2B_{k-1}+1}"
    )

    st.latex(r"B_0=15")

    st.latex(
        r"\boxed{B_k=16\cdot2^k-1}"
    )

    st.dataframe(
        tabela[[
            "k",
            "modelo",
            "T",
            "B",
            "B_recorrencia",
            "B_formula_fechada",
            "bifurcacoes_confirmadas",
        ]],
        hide_index=True,
        width="stretch",
    )

    if tabela["bifurcacoes_confirmadas"].all():
        st.success(
            "Recorrência de bifurcações confirmada "
            "nos seis modelos."
        )
    else:
        st.error("Foram encontradas divergências.")

    st.info(
        "As recorrências pressupõem a duplicação da "
        "quantidade de terminais e a manutenção da "
        "estrutura de árvore binária com uma entrada. "
        "Elas descrevem as contagens dos modelos, "
        "não um processo de crescimento fisiológico."
    )