"""
Aba 2 — Relações, Representações e Propriedades.
Requisitos D1 a D4.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


def formatar_conjunto(elementos):

    return (
        "{"
        + ", ".join(map(str, sorted(elementos)))
        + "}"
    )


def renderizar_aba_d1_d4(resultado_d):

    resultados = {
        dados["modelo"]: dados
        for dados in resultado_d["d1_d4"]
    }

    modelo = st.selectbox(
        "Selecione o modelo para análise:",
        options=list(resultados.keys()),
        key="d_modelo_relacoes",
    )

    dados = resultados[modelo]

    R = dados["relacao"]
    dominio_imagem = dados["dominio_imagem"]

    # ======================================================
    # D1 — Relação pai-filho
    # ======================================================

    st.subheader("D1 — Relação pai-filho")

    st.latex(
        r"R=\{(u,v)\in V\times V:"
        r"\text{ existe um segmento orientado de }u"
        r"\text{ para }v\}"
    )

    st.markdown(
        "Cada segmento vascular determina um par "
        "ordenado, no qual o primeiro elemento é "
        "o ponto pai e o segundo é o ponto filho."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("|V|", dados["num_pontos"])
    col2.metric("|R|", dados["num_pares"])

    col3.metric(
        "|Dom(R)|",
        dominio_imagem["cardinalidade_dominio"],
    )

    col4.metric(
        "|Im(R)|",
        dominio_imagem["cardinalidade_imagem"],
    )

    st.latex(
        r"\operatorname{Dom}(R)"
        r"=\{u\in V:\exists v\in V,\ (u,v)\in R\}"
    )

    st.latex(
        r"\operatorname{Im}(R)"
        r"=\{v\in V:\exists u\in V,\ (u,v)\in R\}"
    )

    with st.expander("Consultar domínio e imagem"):

        st.markdown("**Domínio da relação:**")

        st.code(
            formatar_conjunto(
                dominio_imagem["dominio"]
            ),
            language=None,
        )

        st.markdown("**Imagem da relação:**")

        st.code(
            formatar_conjunto(
                dominio_imagem["imagem"]
            ),
            language=None,
        )

    st.markdown("**Exemplos de pares ordenados:**")

    st.code(
        ", ".join(
            f"({u}, {v})"
            for u, v in sorted(R)[:10]
        ),
        language=None,
    )

    # ======================================================
    # D2 — Representações da relação
    # ======================================================

    st.divider()

    st.subheader("D2 — Representações da relação")

    st.markdown("**Lista de pares ordenados:**")

    tabela_pares = pd.DataFrame(
        dados["lista_pares"]
    )

    st.dataframe(
        tabela_pares,
        hide_index=True,
        width="stretch",
        height=300,
    )

    st.latex(
        r"A_{uv}="
        r"\begin{cases}"
        r"1,&(u,v)\in R\\"
        r"0,&(u,v)\notin R"
        r"\end{cases}"
    )

    matriz = dados["matriz_adjacencia"]

    if matriz is not None:

        st.markdown(
            "**Matriz de adjacência — Nterm016**"
        )

        n = dados["num_pontos"]

        tabela_matriz = pd.DataFrame(
            matriz,
            index=range(n),
            columns=range(n),
        )

        tabela_matriz.index.name = "u / v"

        figura = go.Figure(
            data=go.Heatmap(
                z=matriz,
                x=list(range(n)),
                y=list(range(n)),
                zmin=0,
                zmax=1,
                colorscale=[
                    [0, "#172033"],
                    [1, "#00D9FF"],
                ],
                showscale=False,
                hovertemplate=(
                    "Pai u: %{y}<br>"
                    "Filho v: %{x}<br>"
                    "A[u,v]: %{z}"
                    "<extra></extra>"
                ),
            )
        )

        figura.update_layout(
            template="plotly_dark",
            height=650,
            xaxis_title="Filho v",
            yaxis_title="Pai u",
            margin=dict(
                l=30, r=30, t=20, b=30
            ),
        )

        figura.update_xaxes(
            dtick=1,
            side="top",
        )

        figura.update_yaxes(
            dtick=1,
            autorange="reversed",
            scaleanchor="x",
            scaleratio=1,
        )

        st.plotly_chart(
            figura,
            width="stretch",
            key="d_matriz_adjacencia",
        )

        with st.expander(
            "Consultar matriz numérica completa"
        ):

            st.dataframe(
                tabela_matriz,
                width="stretch",
                height=450,
            )

        soma = sum(
            sum(linha)
            for linha in matriz
        )

        matriz_valida = (
            len(matriz) == n
            and all(
                len(linha) == n
                for linha in matriz
            )
            and soma == len(R)
            and all(
                matriz[u][v] == int((u, v) in R)
                for u in range(n)
                for v in range(n)
            )
        )

        if matriz_valida:
            st.success(
                f"Matriz {n}×{n} validada: "
                f"{soma} entradas iguais a 1."
            )
        else:
            st.error(
                "Inconsistência na matriz de adjacência."
            )

    else:

        st.info(
            "A matriz completa é apresentada para "
            "o Nterm016, conforme o requisito D2. "
            "Os demais modelos são representados "
            "pela lista de pares ordenados."
        )

    # ======================================================
    # D3 — Propriedades e relação inversa
    # ======================================================

    st.divider()

    st.subheader("D3 — Propriedades da relação")

    props = dados["propriedades"]
    props_inversa = dados["propriedades_inversa"]

    nomes = {
        "reflexiva": "Reflexiva",
        "simetrica": "Simétrica",
        "antissimetrica": "Antissimétrica",
        "transitiva": "Transitiva",
    }

    tabela_props = pd.DataFrame([
        {
            "Propriedade": nome,
            "R": "Sim" if props[chave] else "Não",
            "R inversa": (
                "Sim"
                if props_inversa[chave]
                else "Não"
            ),
        }
        for chave, nome in nomes.items()
    ])

    st.dataframe(
        tabela_props,
        hide_index=True,
        width="stretch",
    )

    st.markdown(
        "#### Justificativas e contraexemplos"
    )

    if not props["reflexiva"]:

        par = props[
            "contraexemplo_reflexividade"
        ]

        st.markdown(
            f"**Reflexividade:** não é satisfeita, "
            f"pois {par} não pertence a R."
        )

    if not props["simetrica"]:

        u, v = props[
            "contraexemplo_simetria"
        ]

        st.markdown(
            f"**Simetria:** não é satisfeita, pois "
            f"({u}, {v}) pertence a R, mas "
            f"({v}, {u}) não pertence a R."
        )

    if props["antissimetrica"]:

        st.markdown(
            "**Antissimetria:** satisfeita. "
            "Não existem pontos distintos u e v "
            "com os dois pares (u, v) e (v, u) "
            "simultaneamente em R."
        )

    else:

        st.write(
            "Contraexemplo de antissimetria:",
            props["contraexemplo_antissimetria"],
        )

    if not props["transitiva"]:

        u, v, w = props[
            "contraexemplo_transitividade"
        ]

        st.markdown(
            f"**Transitividade:** não é satisfeita. "
            f"Os pares ({u}, {v}) e ({v}, {w}) "
            f"pertencem a R, mas ({u}, {w}) "
            "não pertence a R."
        )

    st.markdown("#### Relação inversa")

    st.latex(
        r"R^{-1}=\{(v,u):(u,v)\in R\}"
    )

    st.markdown(
        "A relação inversa troca a orientação "
        "dos pares, representando a relação "
        "filho-pai. A inversão preserva a "
        "reflexividade, simetria, antissimetria "
        "e transitividade de uma relação."
    )

    st.metric(
        "|R inversa|",
        len(dados["relacao_inversa"]),
    )

    with st.expander(
        "Consultar pares da relação inversa"
    ):

        st.dataframe(
            pd.DataFrame(
                sorted(dados["relacao_inversa"]),
                columns=["Filho", "Pai"],
            ),
            hide_index=True,
            width="stretch",
        )

    # ======================================================
    # D4 — Função pai
    # ======================================================

    st.divider()

    st.subheader("D4 — Função pai")

    st.latex(
        r"p:V\setminus\{0\}\longrightarrow V"
    )

    st.latex(
        r"p(v)=u\iff(u,v)\in R"
    )

    funcao = dados["funcao_pai"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Domínio da função",
        len(funcao["dominio"]),
    )

    col2.metric(
        "Contradomínio",
        len(funcao["contradominio"]),
    )

    col3.metric(
        "Pontos com pai único",
        len(funcao["funcao_pai"]),
    )

    if funcao["funcao_valida"]:

        st.success(
            "A relação define uma função pai: "
            "cada ponto diferente da entrada "
            "possui exatamente um pai."
        )

    else:

        st.error(
            "A função pai não está bem definida."
        )

        st.write(
            "Pontos sem pai:",
            funcao["vertices_sem_pai"],
        )

        st.write(
            "Pontos com múltiplos pais:",
            funcao["vertices_com_multiplos_pais"],
        )

    if funcao["entrada_sem_pai"]:
        st.success("O ponto de entrada 0 não possui pai.")
    else:
        st.warning("O ponto de entrada possui predecessor.")

    tabela_pais = pd.DataFrame(
        sorted(funcao["funcao_pai"].items()),
        columns=["Filho v", "Pai p(v)"],
    )

    st.dataframe(
        tabela_pais,
        hide_index=True,
        width="stretch",
        height=300,
    )

    st.markdown(
        "#### Validação nos seis modelos"
    )

    tabela_validacao = pd.DataFrame([
        {
            "Modelo": item["modelo"],
            "Pontos": item["num_pontos"],
            "Pais definidos": len(
                item["funcao_pai"]["funcao_pai"]
            ),
            "Entrada sem pai": (
                item["funcao_pai"]["entrada_sem_pai"]
            ),
            "Função válida": (
                item["funcao_pai"]["funcao_valida"]
            ),
        }
        for item in resultado_d["d1_d4"]
    ])

    st.dataframe(
        tabela_validacao,
        hide_index=True,
        width="stretch",
    )