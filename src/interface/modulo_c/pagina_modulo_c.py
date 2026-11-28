"""
Página Principal do Módulo C — Contagem e Recorrências.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import streamlit as st

from src.interface.cache_dados import (
    carregar_modelo_em_cache,
)

from src.modulo_c.modulo_c_contagem import (
    processar_modulo_c,
)

from src.interface.modulo_c.aba_c1_contagem import (
    renderizar_aba_c1,
)

from src.interface.modulo_c.aba_c2_recorrencias import (
    renderizar_aba_c2,
)

from src.interface.modulo_c.aba_renderizador_3d import (
    renderizar_aba_3d,
)

from src.interface.modulo_c.aba_tabelas import (
    renderizar_aba_tabelas,
)

from src.interface.modulo_c.barra_lateral import (
    renderizar_barra_lateral_modulo_c,
)

from src.interface.modulo_c.cartoes_metricas import (
    renderizar_cartoes_metricas,
)


@st.cache_data(show_spinner=False)
def carregar_resultados_c(
    pasta_modelos: str,
) -> dict[str, Any]:
    """
    Processa e armazena em cache os resultados
    dos requisitos C1 e C2.
    """

    return processar_modulo_c(pasta_modelos)


def renderizar_pagina_modulo_c() -> None:
    """
    Orquestra a interface completa do Módulo C:

    - Cabeçalho;
    - Barra lateral;
    - Cartões superiores de métricas;
    - Renderizador 3D;
    - Técnicas de contagem;
    - Relações de recorrência;
    - Tabelas e exportação CSV.
    """

    st.title(
        "📊 CCO Explorer — Módulo C: "
        "Contagem e Relações de Recorrência"
    )

    st.caption(
        "BCC102 — Matemática Discreta II (UFOP) | "
        "Combinatória, Princípio da Inclusão–Exclusão "
        "e Resolução de Recorrências"
    )

    # Barra lateral

    opcoes_lateral = (
        renderizar_barra_lateral_modulo_c()
    )

    pasta_modelos = opcoes_lateral["pasta_modelos"]

    # Carregamento dos dados

    try:

        resultado_c = carregar_resultados_c(
            pasta_modelos
        )

        modelo_ativo = carregar_modelo_em_cache(
            str(
                Path(pasta_modelos)
                / "tree3D_Nterm128.vtk"
            )
        )

    except (OSError, ValueError) as erro:

        st.error(
            f"Não foi possível carregar os modelos: {erro}"
        )

        st.stop()

    # Cartões superiores

    renderizar_cartoes_metricas(resultado_c)

    # Abas principais

    aba_3d, aba_c1, aba_c2, aba_tabelas = st.tabs(
        [
            "Renderizador 3D & Diagnóstico Geométrico",
            "Parte C1 — Técnicas de Contagem",
            "Parte C2 — Relações de Recorrência",
            "Tabelas e Exportação CSV",
        ]
    )

    with aba_3d:

        renderizar_aba_3d(
            modelo_ativo=modelo_ativo,
            resultado_c14=resultado_c[
                "c14_inclusao_exclusao"
            ],
            opcoes_3d=opcoes_lateral,
        )

    with aba_c1:

        renderizar_aba_c1(
            resultado=resultado_c,
        )

    with aba_c2:

        renderizar_aba_c2(
            resultado=resultado_c,
        )

    with aba_tabelas:

        renderizar_aba_tabelas(
            modelo_ativo=modelo_ativo,
            resultado_c=resultado_c,
        )


if __name__ == "__main__":
    renderizar_pagina_modulo_c()