"""
Aba de Tabelas e Exportação CSV — Módulo C.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from typing import Any

import pandas as pd
import streamlit as st

from src.modulo_c.modulo_c_contagem import (
    exportar_resultados_modulo_c,
)


def renderizar_tabela_csv(
    titulo: str,
    linhas: list[dict[str, Any]],
    nome_csv: str,
) -> None:
    """
    Apresenta uma tabela e disponibiliza
    o download dos dados em formato CSV.
    """

    st.markdown(f"### {titulo}")

    df = pd.DataFrame(linhas)

    st.dataframe(
        df,
        width="stretch",
        hide_index=True,
    )

    st.download_button(
        label=f"⬇️ Baixar {nome_csv}",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=nome_csv,
        mime="text/csv",
        key=f"download_{nome_csv}",
    )


def renderizar_aba_tabelas(
    modelo_ativo: dict[str, Any],
    resultado_c: dict[str, Any],
) -> None:
    """
    Apresenta os resultados dos requisitos C1 e C2,
    consultas geométricas e opções de exportação.
    """

    st.subheader("Tabelas e Exportação dos Resultados")

    st.caption(
        "Resultados calculados a partir dos arquivos VTK."
    )

    if st.button(
        "💾 Salvar todos os CSV em resultados/",
        key="c_exportar_todos",
        width="stretch",
    ):
        arquivos = exportar_resultados_modulo_c(
            resultado_c,
            pasta_saida="resultados",
        )

        st.success(
            f"{len(arquivos)} arquivos CSV exportados."
        )

        for arquivo in arquivos:
            st.code(str(arquivo))

    st.divider()

    # C1.1 — Relações estruturais

    linhas_estruturais = []

    for linha in resultado_c["c11_relacoes_estruturais"]:

        linha_csv = {
            chave: valor
            for chave, valor in linha.items()
            if chave != "relacoes"
        }

        linha_csv.update(linha["relacoes"])

        linhas_estruturais.append(linha_csv)

    renderizar_tabela_csv(
        "C1.1 — Relações estruturais",
        linhas_estruturais,
        "c11_relacoes_estruturais.csv",
    )

    st.divider()

    # C1.2 — Combinações

    renderizar_tabela_csv(
        "C1.2 — Combinação de terminais",
        resultado_c["c12_combinacoes"],
        "c12_combinacoes_terminais.csv",
    )

    st.divider()

    # C1.3 — Princípio multiplicativo

    renderizar_tabela_csv(
        "C1.3 — Pares bifurcação-terminal",
        resultado_c["c13_pares"],
        "c13_pares_bifurcacao_terminal.csv",
    )

    st.divider()

    # C1.4 — Inclusão-exclusão

    inclusao = resultado_c["c14_inclusao_exclusao"]

    linha_inclusao = {
        chave: valor
        for chave, valor in inclusao.items()
        if not isinstance(valor, set)
    }

    renderizar_tabela_csv(
        "C1.4 — Inclusão-Exclusão",
        [linha_inclusao],
        "c14_inclusao_exclusao_Nterm128.csv",
    )

    st.divider()

    # Consulta interativa dos segmentos

    st.markdown("### Consulta geométrica dos segmentos")

    A = inclusao["conjunto_A"]
    B = inclusao["conjunto_B"]

    linhas_segmentos = []

    for seg in modelo_ativo["segmentos"]:

        i = seg["id"]

        if i in A and i in B:
            categoria = "Interseção A ∩ B"
        elif i in A:
            categoria = "Somente A"
        elif i in B:
            categoria = "Somente B"
        else:
            categoria = "Fora da união"

        linhas_segmentos.append({
            "id": i,
            "u": seg["u"],
            "v": seg["v"],
            "raio": seg["raio"],
            "comprimento_3d": seg["comprimento_3d"],
            "pertence_A": i in A,
            "pertence_B": i in B,
            "categoria": categoria,
        })

    df_segmentos = pd.DataFrame(linhas_segmentos)

    col1, col2 = st.columns(2)

    with col1:
        categoria_filtro = st.selectbox(
            "Filtrar por categoria:",
            options=[
                "Todas",
                "Somente A",
                "Somente B",
                "Interseção A ∩ B",
                "Fora da união",
            ],
            key="c_filtro_categoria",
        )

    with col2:
        busca_id = st.text_input(
            "Buscar ID do segmento:",
            key="c_busca_segmento",
        )

    df_filtrado = df_segmentos.copy()

    if categoria_filtro != "Todas":
        df_filtrado = df_filtrado[
            df_filtrado["categoria"] == categoria_filtro
        ]

    if busca_id.strip():

        if busca_id.strip().isdigit():
            df_filtrado = df_filtrado[
                df_filtrado["id"] == int(busca_id)
            ]
        else:
            st.warning("Informe um ID inteiro válido.")

    st.caption(
        f"{len(df_filtrado)} segmentos encontrados."
    )

    st.dataframe(
        df_filtrado,
        width="stretch",
        hide_index=True,
    )

    st.download_button(
        label="⬇️ Baixar segmentos filtrados",
        data=df_filtrado.to_csv(index=False).encode("utf-8"),
        file_name="c14_segmentos_filtrados_Nterm128.csv",
        mime="text/csv",
        key="c_download_segmentos",
    )

    st.divider()

    # C2 — Recorrências

    renderizar_tabela_csv(
        "C2 — Relações de recorrência",
        resultado_c["c2_recorrencias"],
        "c2_recorrencias.csv",
    )