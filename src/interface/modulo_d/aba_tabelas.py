"""
Aba 4 — Tabelas e Exportação CSV.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import io
import tempfile
import zipfile

import pandas as pd
import streamlit as st

from src.modulo_d.modulo_d_relacoes import (
    exportar_resultados_modulo_d,
)


@st.cache_data(show_spinner=False)
def preparar_arquivos_csv(resultado_d):

    arquivos_csv = {}

    with tempfile.TemporaryDirectory() as pasta:

        arquivos = exportar_resultados_modulo_d(
            resultado_d,
            pasta_saida=pasta,
        )

        for arquivo in arquivos:

            arquivos_csv[arquivo.name] = (
                arquivo.read_bytes()
            )

    return arquivos_csv


def renderizar_aba_tabelas(resultado_d):

    st.subheader("Tabelas e exportação dos resultados")

    st.markdown(
        "Consulte e exporte os resultados matemáticos "
        "dos requisitos D1 a D6, calculados a partir "
        "dos modelos VTK."
    )

    arquivos = preparar_arquivos_csv(
        resultado_d
    )

    descricoes = {
        "d1_relacoes_pai_filho.csv":
            "D1 — Relações pai-filho dos seis modelos",

        "d2_matriz_adjacencia_Nterm016.csv":
            "D2 — Matriz de adjacência Nterm016",

        "d3_propriedades_relacoes.csv":
            "D3 — Propriedades de R e R inversa",

        "d4_funcao_pai.csv":
            "D4 — Função pai dos seis modelos",

        "d5_fecho_transitivo_Nterm016.csv":
            "D5 — Fecho transitivo Nterm016",

        "d5_ordem_parcial_Nterm016.csv":
            "D5 — Ordem parcial Nterm016",

        "d5_pares_incomparaveis_Nterm016.csv":
            "D5 — Pares incomparáveis Nterm016",

        "d6_classes_equivalencia_Nterm128.csv":
            "D6 — Classes de equivalência Nterm128",

        "d6_relacao_equivalencia_Nterm128.csv":
            "D6 — Relação de equivalência Nterm128",
    }

    tabelas = {
        nome: pd.read_csv(io.BytesIO(conteudo))
        for nome, conteudo in arquivos.items()
    }

    total_registros = sum(
        len(tabela)
        for tabela in tabelas.values()
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Arquivos CSV disponíveis",
        len(arquivos),
    )

    col2.metric(
        "Total de registros",
        total_registros,
    )

    resumo = pd.DataFrame([
        {
            "Resultado": descricoes.get(nome, nome),
            "Arquivo": nome,
            "Registros": len(tabela),
        }
        for nome, tabela in tabelas.items()
    ])

    st.dataframe(
        resumo,
        hide_index=True,
        width="stretch",
    )

    st.divider()

    selecionado = st.selectbox(
        "Selecione uma tabela:",
        options=list(arquivos.keys()),
        format_func=lambda nome: descricoes.get(
            nome, nome
        ),
        key="d_tabela_exportacao",
    )

    tabela = tabelas[selecionado]

    st.markdown(
        f"**Arquivo:** `{selecionado}`"
    )

    st.caption(
        f"{len(tabela)} registros disponíveis."
    )

    st.dataframe(
        tabela,
        hide_index=True,
        width="stretch",
        height=450,
    )

    st.download_button(
        label="📥 Baixar tabela selecionada (CSV)",
        data=arquivos[selecionado],
        file_name=selecionado,
        mime="text/csv",
        key="d_download_csv",
    )

    st.divider()

    st.markdown(
        "#### Exportar todos os resultados"
    )

    buffer_zip = io.BytesIO()

    with zipfile.ZipFile(
        buffer_zip,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
    ) as zip_arquivo:

        for nome, conteudo in arquivos.items():

            zip_arquivo.writestr(
                nome,
                conteudo,
            )

    st.download_button(
        label="📦 Baixar todos os resultados (ZIP)",
        data=buffer_zip.getvalue(),
        file_name="resultados_modulo_d.zip",
        mime="application/zip",
        key="d_download_zip",
    )

    st.caption(
        "Os arquivos são gerados a partir dos resultados "
        "atuais da aplicação. A exportação pela interface "
        "não modifica os CSVs versionados no repositório."
    )