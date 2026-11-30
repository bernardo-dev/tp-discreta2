
"""
Aba B1: Trilha Eletiva — Teoria dos Números Aplicada à Consulta de Segmentos.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import streamlit as st

from src.interface.cache_dados import carregar_modelo_em_cache
from src.modulo_a.modulo_a_vtk import listar_arquivos_vtk


def renderizar_aba_b1() -> None:
    """Renderiza a Trilha 1: Euclides e Teorema Chinês do Resto."""

    st.subheader("B1 — Trilha 1: Algoritmo de Euclides e TCR")

    st.markdown(
        """
        A consulta seleciona os segmentos cujo identificador `i`
        satisfaz simultaneamente:

        - `i ≡ 1 (mod 4)`
        - `i ≡ 2 (mod 5)`
        """
    )

    st.divider()

    # Algoritmo de Euclides para calcular mdc(4, 5)
    st.markdown("### 1. Algoritmo de Euclides")

    st.code(
        """
5 = 1 × 4 + 1
4 = 4 × 1 + 0

mdc(4, 5) = 1
        """,
        language="text",
    )

    st.success("Como mdc(4, 5) = 1, o sistema possui solução única módulo 20.")

    # Resolução pelo Teorema Chinês do Resto
    st.markdown("### 2. Teorema Chinês do Resto")

    st.latex(r"i \equiv 1 \pmod{4}")
    st.latex(r"i \equiv 2 \pmod{5}")

    st.markdown(
        """
        Escrevendo `i = 1 + 4k`, temos:

        `1 + 4k ≡ 2 (mod 5)`

        `4k ≡ 1 (mod 5)`

        Como o inverso de 4 módulo 5 é 4:

        `k ≡ 4 (mod 5)`
        """
    )

    st.latex(r"i = 1 + 4 \cdot 4 = 17")

    st.success("Solução final: i ≡ 17 (mod 20)")

    st.markdown(
        "Portanto, os IDs selecionados são 17, 37, 57, 77, ... "
        "até o limite de segmentos do modelo."
    )

    st.divider()

    # Seleção do modelo
    st.markdown("### 3. Consulta de segmentos")

    arquivos = listar_arquivos_vtk("dados_modelos3D/")

    arquivos_alvo = [
        arq for arq in arquivos
        if "nterm128" in arq.name.lower()
        or "nterm512" in arq.name.lower()
    ]

    if not arquivos_alvo:
        st.warning("Não foram encontrados os modelos Nterm128 e Nterm512.")
        return

    nomes = [arq.name for arq in arquivos_alvo]

    escolhido = st.selectbox(
        "Selecione o modelo para aplicar a consulta:",
        options=nomes,
    )

    caminho = next(
        arq for arq in arquivos_alvo
        if arq.name == escolhido
    )

    modelo = carregar_modelo_em_cache(str(caminho))
    segmentos = modelo["segmentos"]

    total_segmentos = len(segmentos)

    # Consulta simultânea das duas congruências
    ids_selecionados = [
        i for i in range(total_segmentos)
        if i % 4 == 1 and i % 5 == 2
    ]

    # Validação da solução obtida pelo TCR
    ids_tcr = [
        i for i in range(total_segmentos)
        if i % 20 == 17
    ]

    consulta_valida = ids_selecionados == ids_tcr

    st.markdown("### 4. Resultado da consulta")

    st.write("Modelo:", escolhido)
    st.write("Total de segmentos:", total_segmentos)
    st.write("Segmentos selecionados:", len(ids_selecionados))

    st.write("IDs selecionados:")
    st.code(str(ids_selecionados), language="text")

    if consulta_valida:
        st.success(
            "Consulta validada: as duas congruências "
            "coincidem com a classe i ≡ 17 (mod 20)."
        )
    else:
        st.error("A consulta não coincidiu com a solução do TCR.")

    st.markdown("### 5. Verificação das congruências")

    tabela = [
        {
            "ID": i,
            "i mod 4": i % 4,
            "i mod 5": i % 5,
            "i mod 20": i % 20,
        }
        for i in ids_selecionados
    ]

    st.dataframe(tabela, use_container_width=True)

    st.caption(
        "Os IDs dos segmentos são considerados a partir de 0, "
        "conforme a ordem dos segmentos no modelo VTK."
    )
