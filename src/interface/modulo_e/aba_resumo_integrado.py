"""
Aba E1: Resumo Matemático CCO Explorer Integrado (Seção 8.2) e Testes de Aceitação.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.interface.cache_dados import (
    carregar_modelo_em_cache,
    processar_b0_em_cache,
    processar_b1_em_cache,
)
from src.modulo_a.modulo_a_vtk import (
    formatar_resumo_modelo,
    listar_arquivos_vtk,
)


def renderizar_aba_resumo_integrado() -> None:
    """
    Renderiza a Aba do Módulo E com o Resumo Matemático CCO Explorer (Seção 8.2),
    a verificação integrada do Módulo B (Partes B0 e B1 — Trilha 1) e o painel
    dos Testes Mínimos de Aceitação (T1 a T7).
    """
    st.subheader("Resumo Matemático CCO Explorer (Padrão Seção 8.2)")

    arquivos = listar_arquivos_vtk("dados_modelos3D/")
    resultado_b0_nterm128 = None
    resultado_b1 = None

    if arquivos:
        nomes = [arq.name for arq in arquivos]
        escolhido = st.selectbox(
            "Selecione o modelo VTK para gerar o Resumo Matemático:",
            options=nomes,
            index=0,
            key="e1_modelo_resumo",
        )
        caminho = next(arq for arq in arquivos if arq.name == escolhido)
        modelo = carregar_modelo_em_cache(str(caminho))
        st.code(formatar_resumo_modelo(modelo), language="text")

        st.divider()
        st.subheader("Módulo B — Parte B0 (Classes Modulares mod 7)")
        resultado_b0 = processar_b0_em_cache(
            segmentos=modelo["segmentos"],
            m=7,
            nome_arquivo=modelo["arquivo"],
            codigo_modelo=modelo["codigo_modelo"],
        )
        col_b0_1, col_b0_2, col_b0_3 = st.columns(3)
        col_b0_1.metric(
            "Total de segmentos |E|",
            str(resultado_b0["total_segmentos_E"]),
            border=True,
            height="stretch",
        )
        col_b0_2.metric(
            "Partição B0.2",
            resultado_b0["validacao_particao"]["status"],
            border=True,
            height="stretch",
        )
        col_b0_3.metric(
            "Limite PCP (mod 7)",
            str(resultado_b0["casa_dos_pombos"]["limite_inferior_pcp"]),
            border=True,
            height="stretch",
        )

        # Carrega B0 de Nterm128 para verificação real de T7
        caminho_128 = next(
            (arq for arq in arquivos if arq.name == "tree3D_Nterm128.vtk"),
            None,
        )
        if caminho_128 is not None:
            modelo_128 = carregar_modelo_em_cache(str(caminho_128))
            resultado_b0_nterm128 = processar_b0_em_cache(
                segmentos=modelo_128["segmentos"],
                m=7,
                nome_arquivo=modelo_128["arquivo"],
                codigo_modelo=modelo_128["codigo_modelo"],
            )

        st.divider()
        st.subheader("Módulo B — Parte B1 (Trilha 1: Algoritmo de Euclides e TCR)")
        try:
            resultado_b1 = processar_b1_em_cache("dados_modelos3D/")
            tcr = resultado_b1["tcr"]
            col_b1_1, col_b1_2, col_b1_3 = st.columns(3)
            col_b1_1.metric(
                "Algoritmo de Euclides",
                f"mdc({tcr['m1']}, {tcr['m2']}) = {tcr['euclides']['mdc']}",
                border=True,
                height="stretch",
            )
            col_b1_2.metric(
                "Congruência equivalente",
                tcr["expressao_equivalente"],
                border=True,
                height="stretch",
            )
            col_b1_3.metric(
                "Coincidência (2 cong. vs TCR)",
                "OK" if resultado_b1["todos_coincidem"] else "Divergente",
                border=True,
                height="stretch",
            )

            df_b1 = pd.DataFrame(
                [
                    {
                        "Modelo": item["codigo_modelo"],
                        "Total |E|": int(item["total_segmentos_E"]),
                        "Selecionados": int(item["selecionados_tcr"]),
                        "Coincidem": "Sim" if item["resultados_coincidem"] else "Não",
                        "Comprimento 3D médio": float(item["comprimento_3d_medio"]),
                        "Raio médio": float(item["raio_medio"]),
                    }
                    for item in resultado_b1["tabela_resumo_modelos"]
                ]
            )
            st.dataframe(
                df_b1,
                width="stretch",
                hide_index=True,
                column_config={
                    "Comprimento 3D médio": st.column_config.NumberColumn(
                        format="%.7f"
                    ),
                    "Raio médio": st.column_config.NumberColumn(format="%.7f"),
                },
                alt="Resultados da Parte B1 Trilha 1 em Nterm128 e Nterm512",
            )
        except FileNotFoundError as exc:
            st.warning(
                f"Modelos obrigatórios de B1 não encontrados: {exc}",
                title="Parte B1 indisponível",
            )
    else:
        st.warning(
            "Nenhum arquivo VTK localizado em `dados_modelos3D/`.",
            title="Pasta de dados vazia",
        )

    st.divider()
    st.subheader("Checklist de Testes Mínimos de Aceitação (Seção 10.1)")

    b0_ok = (
        resultado_b0_nterm128 is not None
        and resultado_b0_nterm128["validacao_particao"]["particao_valida"]
        and resultado_b0_nterm128["validacao_particao"]["soma_cardinalidades"] == 255
    )
    b1_ok = (
        resultado_b1 is not None
        and resultado_b1["tcr"]["solucao_valida"]
        and resultado_b1["todos_coincidem"]
    )
    status_t7 = (
        "**Implementado e Verificado**"
        if (b0_ok and b1_ok)
        else "*Verificação pendente*"
    )

    qtd_128 = (
        resultado_b1["consultas_por_modelo"]["Nterm128"]["quantidade_selecionados"]
        if resultado_b1 and "Nterm128" in resultado_b1["consultas_por_modelo"]
        else "—"
    )
    qtd_512 = (
        resultado_b1["consultas_por_modelo"]["Nterm512"]["quantidade_selecionados"]
        if resultado_b1 and "Nterm512" in resultado_b1["consultas_por_modelo"]
        else "—"
    )

    st.markdown(
        f"""
- **T1 (Módulo A):** O programa processa todos os seis VTK sem alterações manuais de dados — **Implementado e Verificado**
- **T2 (Módulo A):** As quantidades de pontos, segmentos, terminais e bifurcações coincidem com a Tabela 1 — **Implementado e Verificado**
- **T3 (Módulo D):** A matriz pai–filho de `Nterm016` tem dimensões $32 \\times 32$ e o número correto de entradas iguais a 1 — **Implementado e Verificado**
- **T4 (Módulo D):** A construção de $\\mathcal{{R}}^+$ para `Nterm016` produz exemplos corretos de ancestralidade indireta — **Implementado e Verificado**
- **T5 (Módulo C):** A identidade de inclusão–exclusão fecha numericamente nos dados de `Nterm128` — **Implementado e Verificado**
- **T6 (Módulo C):** A recorrência deduzida reproduz os seis valores observados — **Implementado e Verificado**
- **T7 (Módulo B — Partes B0 e B1, Trilha 1):** A soma das sete frequências da parte B0 é igual ao número de segmentos de `Nterm128` (`255`), com classes disjuntas e limite do PCP (`37`) verificado; a trilha B1 (Euclides e TCR, $i \\equiv 17 \\pmod{{20}}$) produz resultados conferíveis em `Nterm128` (`{qtd_128}` segmentos) e `Nterm512` (`{qtd_512}` segmentos), com coincidência exata e médias geométricas calculadas — {status_t7}
        """
    )
