"""
Aba 1 — Renderizador 3D e Diagnóstico de Ancestralidade.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.interface.modulo_d.grafico_3d import (
    construir_figura_3d_ancestralidade,
)

from src.modulo_d.d5_d6_fechos_ordem import (
    consultar_ancestralidade,
)


def renderizar_aba_3d(
    modelo_ativo,
    resultado_d5,
    opcoes_3d,
):

    ponto_id = opcoes_3d["ponto_id"]

    consulta = consultar_ancestralidade(
        ponto_id,
        resultado_d5["fecho_transitivo"],
        resultado_d5["vertices"],
    )

    st.subheader(
        "Visualização da ancestralidade vascular"
    )

    st.info(
        f"**Modelo:** Nterm016 | "
        f"**Ponto selecionado:** {ponto_id} | "
        f"**Ancestrais:** {consulta['total_ancestrais']} | "
        f"**Descendentes:** {consulta['total_descendentes']} | "
        f"**Incomparáveis:** {consulta['total_incomparaveis']}"
    )

    figura = construir_figura_3d_ancestralidade(
        modelo_a=modelo_ativo,
        resultado_d5=resultado_d5,
        ponto_id=ponto_id,
        espessura_proporcional=opcoes_3d[
            "espessura_proporcional"
        ],
        fator_espessura=opcoes_3d[
            "fator_espessura"
        ],
        mostrar_ids=opcoes_3d["mostrar_ids"],
        mostrar_incomparaveis=opcoes_3d[
            "mostrar_incomparaveis"
        ],
    )

    st.plotly_chart(
        figura,
        width="stretch",
        key="d_grafico_3d",
    )

    st.caption(
        "As coordenadas e os raios são obtidos "
        "dos dados originais do arquivo VTK."
    )

    st.divider()

    st.subheader(
        "Diagnóstico da relação de ancestralidade"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Ancestrais",
        consulta["total_ancestrais"],
    )

    col2.metric(
        "Descendentes",
        consulta["total_descendentes"],
    )

    col3.metric(
        "Incomparáveis",
        consulta["total_incomparaveis"],
    )

    tabela = pd.DataFrame([
        {
            "Categoria": "Ancestrais",
            "Cardinalidade": consulta["total_ancestrais"],
            "Identificadores": str(
                consulta["ancestrais"]
            ),
        },
        {
            "Categoria": "Descendentes",
            "Cardinalidade": consulta["total_descendentes"],
            "Identificadores": str(
                consulta["descendentes"]
            ),
        },
        {
            "Categoria": "Incomparáveis",
            "Cardinalidade": consulta["total_incomparaveis"],
            "Identificadores": str(
                consulta["incomparaveis"]
            ),
        },
    ])

    st.dataframe(
        tabela,
        hide_index=True,
        width="stretch",
    )

    st.latex(
        r"R^+=\bigcup_{k\geq1}R^k"
    )

    st.markdown(
        "O fecho transitivo representa a existência "
        "de caminhos orientados entre os pontos. "
        "O renderizador destaca os segmentos reais "
        "da árvore vascular, sem criar novos vasos "
        "para representar relações indiretas."
    )

    total = (
        consulta["total_ancestrais"]
        + consulta["total_descendentes"]
        + consulta["total_incomparaveis"]
        + 1
    )

    if total == len(resultado_d5["vertices"]):
        st.success(
            "A classificação contempla todos os pontos "
            "do modelo, incluindo o ponto selecionado."
        )
    else:
        st.error(
            "Inconsistência na classificação dos pontos."
        )