"""
Página Principal do Módulo D — Relações e Propriedades.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from src.modulo_a.modulo_a_vtk import (
    ARQUIVOS_MODELOS_VTK,
)

from src.modulo_d.modulo_d_relacoes import (
    processar_modulo_d,
)

from src.interface.modulo_d.barra_lateral import (
    renderizar_barra_lateral_modulo_d,
)

from src.interface.modulo_d.cartoes_metricas import (
    renderizar_cartoes_metricas,
)

from src.interface.modulo_d.aba_renderizador_3d import (
    renderizar_aba_3d,
)

from src.interface.modulo_d.aba_d1_d4_relacoes import (
    renderizar_aba_d1_d4,
)

from src.interface.modulo_d.aba_d5_d6_fechos_ordem import (
    renderizar_aba_d5_d6,
)

from src.interface.modulo_d.aba_tabelas import (
    renderizar_aba_tabelas,
)


@st.cache_data(show_spinner=False)
def carregar_resultados_d(
    pasta_modelos,
    assinatura_arquivos,
):
    """
    Processa e armazena os resultados do Módulo D.

    A assinatura permite atualizar o cache quando
    os arquivos VTK forem modificados.
    """

    return processar_modulo_d(pasta_modelos)


def renderizar_pagina_modulo_d():

    st.title(
        "🔗 CCO Explorer — Módulo D: "
        "Relações, Representações e Propriedades"
    )

    st.caption(
        "BCC102 — Matemática Discreta II (UFOP) | "
        "Relação Pai-Filho, Matriz de Adjacência, "
        "Função Pai, Fecho Transitivo, Ordem Parcial "
        "e Equivalência Modular"
    )

    # Barra lateral.

    opcoes = renderizar_barra_lateral_modulo_d()

    pasta_modelos = opcoes["pasta_modelos"]

    # Carregamento dos dados.

    try:

        pasta = Path(pasta_modelos)

        assinatura = tuple(
            (
                nome,
                (pasta / nome).stat().st_mtime_ns,
                (pasta / nome).stat().st_size,
            )
            for nome in ARQUIVOS_MODELOS_VTK
        )

        with st.spinner(
            "Processando relações dos modelos VTK..."
        ):

            resultado_d = carregar_resultados_d(
                pasta_modelos,
                assinatura,
            )

    except Exception as erro:

        st.error(
            "Não foi possível processar os modelos VTK."
        )

        st.exception(erro)

        st.stop()

    # Cartões de métricas.

    renderizar_cartoes_metricas(
        resultado_d
    )

    st.divider()

    # Organização das abas.

    (
        aba_3d,
        aba_relacoes,
        aba_fechos,
        aba_tabelas,
    ) = st.tabs([
        "🧬 Renderizador 3D & Diagnóstico",
        "D1–D4 — Relações e Propriedades",
        "D5–D6 — Fechos, Ordem e Equivalência",
        "📋 Tabelas e Exportação CSV",
    ])

    with aba_3d:

        renderizar_aba_3d(
            modelo_ativo=resultado_d["modelo016"],
            resultado_d5=resultado_d["d5"],
            opcoes_3d=opcoes,
        )

    with aba_relacoes:

        renderizar_aba_d1_d4(
            resultado_d
        )

    with aba_fechos:

        renderizar_aba_d5_d6(
            resultado_d
        )

    with aba_tabelas:

        renderizar_aba_tabelas(
            resultado_d
        )


if __name__ == "__main__":

    renderizar_pagina_modulo_d()