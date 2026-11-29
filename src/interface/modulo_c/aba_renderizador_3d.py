"""
Aba 1 — Renderizador 3D e Diagnóstico Geométrico.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from typing import Any

import pandas as pd
import streamlit as st

from src.interface.modulo_c.grafico_3d import (
    construir_figura_3d_inclusao_exclusao,
)


def renderizar_aba_3d(
    modelo_ativo: dict[str, Any],
    resultado_c14: dict[str, Any],
    opcoes_3d: dict[str, Any],
) -> None:
    """
    Renderiza a árvore vascular do Nterm128
    com destaque para os conjuntos geométricos.
    """

    A = resultado_c14["conjunto_A"]
    B = resultado_c14["conjunto_B"]

    universo = {
        seg["id"]
        for seg in modelo_ativo["segmentos"]
    }

    conjuntos = {
        "Todos os conjuntos": universo,
        "Conjunto A": A,
        "Conjunto B": B,
        "Somente A": A - B,
        "Somente B": B - A,
        "Interseção A ∩ B": A & B,
        "União A ∪ B": A | B,
        "Fora da união": universo - (A | B),
    }

    destaque = opcoes_3d["conjunto_destaque"]
    ids_destaque = conjuntos[destaque]

    st.info(
        f"**Modelo:** Nterm128 | "
        f"**Conjunto destacado:** {destaque} | "
        f"**Cardinalidade:** {len(ids_destaque)} segmentos | "
        f"**Raio mediano:** "
        f"{resultado_c14['raio_mediano']:.7f} | "
        f"**Comprimento mediano:** "
        f"{resultado_c14['comprimento_mediano']:.7f}"
    )

    figura = construir_figura_3d_inclusao_exclusao(
        modelo_a=modelo_ativo,
        resultado_c14=resultado_c14,
        conjunto_destaque=destaque,
        espessura_proporcional=opcoes_3d[
            "espessura_proporcional"
        ],
        fator_espessura=opcoes_3d["fator_espessura"],
        mostrar_pontos_medios=opcoes_3d[
            "mostrar_pontos_medios"
        ],
        mostrar_entrada=opcoes_3d["mostrar_entrada"],
    )

    st.plotly_chart(
        figura,
        width="stretch",
        key="c_grafico_3d",
    )

    st.divider()

    # Diagnóstico geométrico

    st.subheader("Diagnóstico dos conjuntos geométricos")

    st.latex(r"A=\{i:r_i\geq r_{\mathrm{med}}\}")
    st.latex(r"B=\{i:\ell_i\geq\ell_{\mathrm{med}}\}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("|A|", len(A))
    col2.metric("|B|", len(B))
    col3.metric("|A ∩ B|", len(A & B))
    col4.metric("|A ∪ B|", len(A | B))

    st.latex(r"|A\cup B|=|A|+|B|-|A\cap B|")

    st.latex(
        f"{len(A | B)} = "
        f"{len(A)} + {len(B)} - {len(A & B)}"
    )

    if resultado_c14["inclusao_exclusao_confirmada"]:
        st.success(
            "Princípio da Inclusão–Exclusão confirmado."
        )
    else:
        st.error("Falha na validação matemática.")

    st.markdown("### Distribuição dos segmentos")

    distribuicao = pd.DataFrame({
        "Categoria": [
            "Somente A",
            "Somente B",
            "Interseção A ∩ B",
            "Fora da união",
        ],
        "Quantidade": [
            len(A - B),
            len(B - A),
            len(A & B),
            len(universo - (A | B)),
        ],
    })

    st.bar_chart(
        distribuicao,
        x="Categoria",
        y="Quantidade",
    )

    st.markdown(
        """
        **Interpretação geométrica:** a interseção
        identifica os segmentos que satisfazem
        simultaneamente os critérios de raio e
        comprimento 3D. A união identifica os segmentos
        que satisfazem pelo menos um desses critérios.

        A classificação representa uma consulta
        matemática às características geométricas,
        sem atribuir significado fisiológico aos conjuntos.
        """
    )

    with st.expander("Consultar IDs do conjunto destacado"):
        st.write(sorted(ids_destaque))