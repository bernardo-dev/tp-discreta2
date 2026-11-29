"""
Aba 3 — Fecho Transitivo, Ordem Parcial e Equivalência.
Requisitos D5 e D6.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.modulo_d.d5_d6_fechos_ordem import (
    consultar_ancestralidade,
    sao_congruentes,
)


def renderizar_aba_d5_d6(resultado_d):

    d5 = resultado_d["d5"]
    d6 = resultado_d["d6"]

    # ======================================================
    # D5 — Fecho transitivo
    # ======================================================

    st.subheader("D5 — Fecho transitivo e ordem parcial")

    st.info("Modelo de referência: Nterm016.")

    st.latex(
        r"R^+=\bigcup_{k\geq1}R^k"
    )

    st.markdown(
        "O fecho transitivo é a menor relação "
        "transitiva que contém R. Ele representa "
        "a ancestralidade estrita na árvore vascular."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "|R|",
        d5["num_pares_relacao"],
    )

    col2.metric(
        "|R⁺|",
        d5["num_pares_fecho"],
    )

    col3.metric(
        "Pares indiretos",
        d5["num_pares_indiretos"],
    )

    col4.metric(
        "Pares da ordem",
        d5["num_pares_ordem"],
    )

    st.markdown("#### Construção do fecho transitivo")

    st.latex(
        r"(u,v)\in R^+\land(v,w)\in R^+"
        r"\Longrightarrow(u,w)\in R^+"
    )

    st.markdown(
        "O algoritmo começa com os pares de R e "
        "realiza composições sucessivas. Sempre "
        "que encontra (u, v) e (v, w), acrescenta "
        "(u, w). O processo termina quando não "
        "há novos pares a inserir."
    )

    st.latex(
        rf"|R^+\setminus R|="
        rf"{d5['num_pares_fecho']}-"
        rf"{d5['num_pares_relacao']}="
        rf"{d5['num_pares_indiretos']}"
    )

    st.markdown(
        "**Exemplos de ancestralidade indireta:**"
    )

    st.dataframe(
        pd.DataFrame(
            d5["exemplos_ancestralidade_indireta"],
            columns=["Ancestral", "Descendente"],
        ),
        hide_index=True,
        width="stretch",
    )

    # Exemplo real de composição.

    R = d5["relacao"]

    exemplo = next(
        (
            (u, v, w)
            for u, v in sorted(R)
            for x, w in sorted(R)
            if v == x
            and (u, w) not in R
        ),
        None,
    )

    if exemplo is not None:

        u, v, w = exemplo

        st.markdown(
            "**Exemplo de composição de pares reais:**"
        )

        st.latex(
            rf"({u},{v})\in R,\quad"
            rf"({v},{w})\in R"
        )

        st.latex(
            rf"\Longrightarrow({u},{w})\in R^+"
        )

        if (u, w) in d5["fecho_transitivo"]:
            st.success(
                "O par indireto foi confirmado "
                "no fecho transitivo."
            )

    with st.expander(
        "Consultar fecho transitivo completo"
    ):

        tabela_fecho = pd.DataFrame([
            {
                "Ancestral": u,
                "Descendente": v,
                "Tipo": (
                    "Direta"
                    if (u, v) in R
                    else "Indireta"
                ),
            }
            for u, v in sorted(
                d5["fecho_transitivo"]
            )
        ])

        st.dataframe(
            tabela_fecho,
            hide_index=True,
            width="stretch",
        )

    # Ordem parcial.

    st.divider()

    st.markdown("#### Ordem parcial de ancestralidade")

    st.latex(
        r"\preceq\;=\;R^+\cup\Delta_V"
    )

    st.latex(
        r"\Delta_V=\{(v,v):v\in V\}"
    )

    st.latex(
        rf"|\preceq|="
        rf"{d5['num_pares_fecho']}+"
        rf"{len(d5['vertices'])}="
        rf"{d5['num_pares_ordem']}"
    )

    props = d5["propriedades_ordem"]

    tabela_ordem = pd.DataFrame([
        {
            "Propriedade": "Reflexividade",
            "Satisfeita": props["reflexiva"],
        },
        {
            "Propriedade": "Antissimetria",
            "Satisfeita": props["antissimetrica"],
        },
        {
            "Propriedade": "Transitividade",
            "Satisfeita": props["transitiva"],
        },
    ])

    st.dataframe(
        tabela_ordem,
        hide_index=True,
        width="stretch",
    )

    st.markdown(
        "**Reflexividade:** a diagonal contém "
        "todos os pares (v, v).\n\n"
        "**Antissimetria:** a estrutura vascular "
        "não possui ciclos orientados. Assim, "
        "dois pontos distintos não podem ser "
        "ancestrais um do outro.\n\n"
        "**Transitividade:** a composição de "
        "caminhos orientados produz outro caminho. "
        "Os pares da diagonal não alteram "
        "essa propriedade."
    )

    if d5["ordem_parcial_valida"]:

        st.success(
            "A relação de ancestralidade reflexiva "
            "é uma ordem parcial."
        )

    else:

        st.error(
            "A relação não satisfaz as propriedades "
            "de uma ordem parcial."
        )

    with st.expander(
        "Consultar relação de ordem completa"
    ):

        st.dataframe(
            pd.DataFrame(
                sorted(d5["ordem_parcial"]),
                columns=["u", "v"],
            ),
            hide_index=True,
            width="stretch",
        )

    # Incomparabilidade.

    st.markdown("#### A ordem é total?")

    if not d5["ordem_total"]:

        st.warning(
            "Não. Existem pontos distintos que "
            "não são comparáveis pela ancestralidade."
        )

    else:

        st.success("A ordem é total.")

    st.metric(
        "Pares distintos incomparáveis",
        d5["num_pares_incomparaveis"],
    )

    if d5["exemplos_incomparaveis"]:

        u, v = d5["exemplos_incomparaveis"][0]

        st.latex(
            rf"{u}\npreceq {v}"
            rf"\quad\land\quad"
            rf"{v}\npreceq {u}"
        )

        st.markdown(
            f"Os pontos {u} e {v} constituem "
            "um contraexemplo à ordem total."
        )

    with st.expander(
        "Consultar pares incomparáveis"
    ):

        st.dataframe(
            pd.DataFrame(
                d5["pares_incomparaveis"],
                columns=["u", "v"],
            ),
            hide_index=True,
            width="stretch",
        )

    # Consulta interativa.

    st.markdown("#### Consulta de ancestralidade")

    ponto = st.selectbox(
        "Selecione um ponto:",
        options=sorted(d5["vertices"]),
        key="d5_consulta_ponto",
    )

    consulta = consultar_ancestralidade(
        ponto,
        d5["fecho_transitivo"],
        d5["vertices"],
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

    st.write(
        "Ancestrais:",
        consulta["ancestrais"],
    )

    st.write(
        "Descendentes:",
        consulta["descendentes"],
    )

    st.write(
        "Incomparáveis:",
        consulta["incomparaveis"],
    )

    # ======================================================
    # D6 — Equivalência modular
    # ======================================================

    st.divider()

    st.subheader("D6 — Relação de equivalência modular")

    st.info(
        "Modelo de referência: Nterm128. "
        "Integração com o agrupamento do Módulo B0."
    )

    st.latex(
        r"i\sim j\iff i\equiv j\pmod{7}"
    )

    st.latex(
        r"i\sim j\iff 7\mid(i-j)"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Segmentos",
        d6["total_segmentos"],
    )

    col2.metric(
        "Classes de equivalência",
        d6["num_classes_nao_vazias"],
    )

    col3.metric(
        "Pares de equivalência",
        d6["num_pares_equivalencia"],
    )

    st.markdown("#### Demonstração das propriedades")

    st.markdown("**Reflexividade**")

    st.latex(
        r"i-i=0=7\cdot0"
        r"\Longrightarrow i\sim i"
    )

    st.markdown("**Simetria**")

    st.latex(
        r"i-j=7k"
        r"\Longrightarrow j-i=-7k"
        r"\Longrightarrow j\sim i"
    )

    st.markdown("**Transitividade**")

    st.latex(
        r"i-j=7k,\quad j-h=7l"
    )

    st.latex(
        r"i-h=7(k+l)"
        r"\Longrightarrow i\sim h"
    )

    tabela_props = pd.DataFrame([
        {
            "Propriedade": "Reflexividade",
            "Satisfeita": d6["reflexiva"],
        },
        {
            "Propriedade": "Simetria",
            "Satisfeita": d6["simetrica"],
        },
        {
            "Propriedade": "Transitividade",
            "Satisfeita": d6["transitiva"],
        },
    ])

    st.dataframe(
        tabela_props,
        hide_index=True,
        width="stretch",
    )

    if d6["equivalencia_valida"]:

        st.success(
            "A congruência módulo 7 é uma "
            "relação de equivalência."
        )

    else:

        st.error(
            "A relação de equivalência não foi validada."
        )

    # Classes de equivalência.

    st.markdown("#### Classes de equivalência")

    st.latex(
        r"C_j=\{i\in S:i\bmod7=j\},"
        r"\quad j\in\{0,\ldots,6\}"
    )

    tabela_classes = pd.DataFrame([
        {
            "Classe": classe["classe"],
            "Resto": classe["resto"],
            "Cardinalidade": classe["cardinalidade"],
            "Identificadores": ", ".join(
                map(str, classe["identificadores"])
            ),
        }
        for classe in d6["tabela_classes"]
    ])

    st.dataframe(
        tabela_classes,
        hide_index=True,
        width="stretch",
    )

    figura = px.bar(
        tabela_classes,
        x="Classe",
        y="Cardinalidade",
        color="Classe",
        text="Cardinalidade",
        title="Distribuição das classes módulo 7",
    )

    figura.update_layout(
        template="plotly_dark",
        showlegend=False,
    )

    st.plotly_chart(
        figura,
        width="stretch",
        key="d6_grafico_classes",
    )

    st.latex(
        r"|\sim|=\sum_{j=0}^{6}|C_j|^2"
    )

    soma = sum(
        classe["cardinalidade"] ** 2
        for classe in d6["tabela_classes"]
    )

    st.latex(
        rf"|\sim|={soma}"
    )

    if d6["correspondencia_b0"]:

        st.success(
            "As sete classes de equivalência "
            "coincidem exatamente com a partição "
            "construída no Módulo B0."
        )

    else:

        st.error(
            "As classes não coincidem com o Módulo B0."
        )

    # Consulta interativa de congruência.

    st.markdown("#### Consultar congruência entre segmentos")

    ids = sorted(d6["identificadores"])

    col1, col2 = st.columns(2)

    with col1:

        i = st.selectbox(
            "Segmento i:",
            options=ids,
            index=0,
            key="d6_segmento_i",
        )

    with col2:

        j = st.selectbox(
            "Segmento j:",
            options=ids,
            index=ids.index(7) if 7 in ids else 0,
            key="d6_segmento_j",
        )

    m = d6["modulo_m"]

    st.latex(
        rf"{i}\bmod {m}={i % m},"
        rf"\quad {j}\bmod {m}={j % m}"
    )

    if sao_congruentes(i, j, m):

        st.success(
            f"Os segmentos {i} e {j} pertencem "
            "à mesma classe de equivalência."
        )

    else:

        st.warning(
            f"Os segmentos {i} e {j} pertencem "
            "a classes de equivalência distintas."
        )

    st.caption(
        "A classificação modular utiliza identificadores "
        "dos segmentos. Ela não implica equivalência "
        "geométrica ou fisiológica."
    )