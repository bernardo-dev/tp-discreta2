"""
Aba C1 — Técnicas de Contagem e Inclusão-Exclusão.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from typing import Any

import pandas as pd
import streamlit as st


def renderizar_aba_c1(
    resultado: dict[str, Any],
) -> None:

    st.subheader(
        "C1 — Técnicas de Contagem e Inclusão-Exclusão"
    )

    
    # ==========================================================================
    # C1.1 — Relações Estruturais
    # ==========================================================================

    st.markdown("### C1.1 — Relações estruturais")

    st.latex(r"|V| = 1 + B + T")
    st.latex(r"|E| = |V| - 1 = 1 + 2B")
    st.latex(r"B = T - 1")
    st.latex(r"|V| = 2T,\qquad |E| = 2T - 1")

    st.markdown(
        "Considerando uma entrada, bifurcações com duas "
        "saídas e terminais sem saída, podemos estabelecer "
        "as identidades estruturais acima."
    )

    linhas = []

    for linha in resultado["c11_relacoes_estruturais"]:
        linhas.append({
            "Modelo": linha["modelo"],
            "T": linha["T"],
            "B": linha["B"],
            "|V|": linha["V"],
            "|E|": linha["E"],
            "Validação": (
                "Confirmada"
                if linha["todas_confirmadas"]
                else "Inconsistente"
            ),
        })

    tabela = pd.DataFrame(linhas)

    st.dataframe(
        tabela,
        hide_index=True,
        width="stretch",
    )

    if all(
        linha["todas_confirmadas"]
        for linha in resultado["c11_relacoes_estruturais"]
    ):
        st.success(
            "Todas as relações estruturais foram confirmadas."
        )
    else:
        st.error("Foram encontradas inconsistências.")

    st.divider()

    # ==========================================================================
    # C1.2 — Combinação de Terminais
    # ==========================================================================

    st.markdown("### C1.2 — Combinação de terminais")

    st.latex(r"\binom{T}{2} = \frac{T(T-1)}{2}")

    st.markdown(
        "Utilizamos combinação simples porque os dois "
        "terminais devem ser distintos e a ordem da "
        "escolha não importa."
    )

    tabela_combinacoes = pd.DataFrame(
        resultado["c12_combinacoes"]
    )

    st.dataframe(
        tabela_combinacoes,
        hide_index=True,
        width="stretch",
    )

    st.divider()

    # ==========================================================================
    # C1.3 — Princípio Multiplicativo
    # ==========================================================================

    st.markdown("### C1.3 — Princípio multiplicativo")

    st.latex(r"|\mathcal{B}\times\mathcal{T}| = B\cdot T")

    st.markdown(
        "Cada bifurcação pode ser associada a qualquer "
        "terminal, formando um par ordenado (b, t). "
        "Essa contagem não exige uma conexão entre eles."
    )

    tabela_pares = pd.DataFrame(
        resultado["c13_pares"]
    )

    st.dataframe(
        tabela_pares,
        hide_index=True,
        width="stretch",
    )

    st.divider()

    # ==========================================================================
    # C1.4 — Inclusão-Exclusão Geométrica
    # ==========================================================================

    st.markdown(
        "### C1.4 — Inclusão-Exclusão Geométrica"
    )

    st.caption("Modelo analisado: Nterm128")

    inclusao = resultado["c14_inclusao_exclusao"]

    col1, col2 = st.columns(2)

    col1.metric(
        "Raio mediano",
        f"{inclusao['raio_mediano']:.7f}",
    )

    col2.metric(
        "Comprimento 3D mediano",
        f"{inclusao['comprimento_mediano']:.7f}",
    )

    st.latex(r"A = \{i:r_i\geq r_{\mathrm{med}}\}")
    st.latex(r"B = \{i:\ell_i\geq\ell_{\mathrm{med}}\}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("|A|", inclusao["cardinalidade_A"])
    col2.metric("|B|", inclusao["cardinalidade_B"])

    col3.metric(
        "|A ∩ B|",
        inclusao["cardinalidade_intersecao"],
    )

    col4.metric(
        "|A ∪ B|",
        inclusao["cardinalidade_uniao"],
    )

    st.latex(
        r"|A\cup B|=|A|+|B|-|A\cap B|"
    )

    st.latex(
        f"{inclusao['cardinalidade_uniao']} = "
        f"{inclusao['cardinalidade_A']} + "
        f"{inclusao['cardinalidade_B']} - "
        f"{inclusao['cardinalidade_intersecao']}"
    )

    if inclusao["inclusao_exclusao_confirmada"]:
        st.success(
            "Princípio da inclusão-exclusão confirmado!"
        )
    else:
        st.error("A igualdade não foi confirmada.")

    # Distribuição dos segmentos nos conjuntos
    A = inclusao["conjunto_A"]
    B = inclusao["conjunto_B"]

    distribuicao = pd.DataFrame({
        "Categoria": [
            "Somente A",
            "Somente B",
            "A e B",
            "Nenhum",
        ],
        "Quantidade": [
            len(A - B),
            len(B - A),
            len(A & B),
            inclusao["total_segmentos"] - len(A | B),
        ],
    })

    st.bar_chart(
        distribuicao,
        x="Categoria",
        y="Quantidade",
    )

    st.markdown(
        """
        **Interpretação geométrica:** a interseção contém
        segmentos que possuem simultaneamente raio e
        comprimento 3D maiores ou iguais às respectivas
        medianas. A união contém segmentos que satisfazem
        pelo menos um desses critérios.
        """
    )

    with st.expander("Consultar IDs dos conjuntos"):
        st.write("Conjunto A:", sorted(A))
        st.write("Conjunto B:", sorted(B))
        st.write("Interseção:", sorted(A & B))
        st.write("União:", sorted(A | B))