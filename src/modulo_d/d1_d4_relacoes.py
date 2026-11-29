"""
D1 a D4 — Relação Pai-Filho, Representações,
Propriedades e Função Associada.

Projeto: CCO Explorer
BCC102 — Matemática Discreta II — UFOP
"""

from __future__ import annotations

from typing import Any


# ==========================================================
# D1 — Relação pai-filho
# ==========================================================

def construir_relacao_pai_filho(
    modelo: dict[str, Any],
) -> set[tuple[int, int]]:
    """Constrói R a partir dos segmentos orientados."""

    return {
        (int(seg["u"]), int(seg["v"]))
        for seg in modelo["segmentos"]
    }


def calcular_dominio_imagem(
    relacao: set[tuple[int, int]],
) -> dict[str, Any]:
    """Determina o domínio e a imagem da relação."""

    dominio = {u for u, v in relacao}
    imagem = {v for u, v in relacao}

    return {
        "dominio": dominio,
        "imagem": imagem,
        "cardinalidade_dominio": len(dominio),
        "cardinalidade_imagem": len(imagem),
    }


# ==========================================================
# D2 — Representações da relação
# ==========================================================

def gerar_lista_pares(
    relacao: set[tuple[int, int]],
) -> list[dict[str, int]]:
    """Gera uma lista ordenada dos pares de R."""

    return [
        {"u": u, "v": v}
        for u, v in sorted(relacao)
    ]


def construir_matriz_adjacencia(
    relacao: set[tuple[int, int]],
    num_pontos: int,
) -> list[list[int]]:
    """Constrói a matriz booleana da relação."""

    matriz = [
        [0 for _ in range(num_pontos)]
        for _ in range(num_pontos)
    ]

    for u, v in relacao:
        matriz[u][v] = 1

    return matriz


# ==========================================================
# D3 — Propriedades da relação
# ==========================================================

def analisar_propriedades_relacao(
    relacao: set[tuple[int, int]],
    vertices: set[int],
) -> dict[str, Any]:
    """
    Verifica reflexividade, simetria,
    antissimetria e transitividade.

    Retorna também contraexemplos quando
    uma propriedade não é satisfeita.
    """

    pares = sorted(relacao)

    # Reflexividade

    contra_reflexividade = next(
        (
            (v, v)
            for v in sorted(vertices)
            if (v, v) not in relacao
        ),
        None,
    )

    # Simetria

    contra_simetria = next(
        (
            (u, v)
            for u, v in pares
            if (v, u) not in relacao
        ),
        None,
    )

    # Antissimetria

    contra_antissimetria = next(
        (
            (u, v)
            for u, v in pares
            if u != v and (v, u) in relacao
        ),
        None,
    )

    # Transititividade

    contra_transitividade = None

    for u, v in pares:

        for x, w in pares:

            if v == x and (u, w) not in relacao:

                contra_transitividade = (u, v, w)
                break

        if contra_transitividade is not None:
            break

    return {
        "reflexiva": contra_reflexividade is None,
        "simetrica": contra_simetria is None,
        "antissimetrica": contra_antissimetria is None,
        "transitiva": contra_transitividade is None,

        "contraexemplo_reflexividade":
            contra_reflexividade,

        "contraexemplo_simetria":
            contra_simetria,

        "contraexemplo_antissimetria":
            contra_antissimetria,

        "contraexemplo_transitividade":
            contra_transitividade,
    }


def construir_relacao_inversa(
    relacao: set[tuple[int, int]],
) -> set[tuple[int, int]]:
    """Constrói R inversa, trocando u e v."""

    return {
        (v, u)
        for u, v in relacao
    }


# ==========================================================
# D4 — Função pai
# ==========================================================

def verificar_funcao_pai(
    relacao: set[tuple[int, int]],
    vertices: set[int],
    entrada_id: int = 0,
) -> dict[str, Any]:
    """
    Verifica se cada ponto não inicial possui
    exatamente um pai.
    """

    dominio = vertices - {entrada_id}

    pais_por_vertice = {
        v: set()
        for v in vertices
    }

    for u, v in relacao:
        pais_por_vertice[v].add(u)

    sem_pai = sorted(
        v for v in dominio
        if len(pais_por_vertice[v]) == 0
    )

    multiplos_pais = {
        v: sorted(pais_por_vertice[v])
        for v in sorted(dominio)
        if len(pais_por_vertice[v]) > 1
    }

    funcao_valida = (
        not sem_pai
        and not multiplos_pais
    )

    funcao_pai = {
        v: next(iter(pais_por_vertice[v]))
        for v in sorted(dominio)
        if len(pais_por_vertice[v]) == 1
    }

    return {
        "entrada_id": entrada_id,
        "dominio": dominio,
        "contradominio": vertices,
        "funcao_pai": funcao_pai,
        "pais_por_vertice": pais_por_vertice,
        "vertices_sem_pai": sem_pai,
        "vertices_com_multiplos_pais": multiplos_pais,
        "entrada_sem_pai":
            len(pais_por_vertice[entrada_id]) == 0,
        "funcao_valida": funcao_valida,
    }


# ==========================================================
# Integração dos requisitos D1 a D4
# ==========================================================

def analisar_relacoes_modelo(
    modelo: dict[str, Any],
    gerar_matriz: bool = False,
) -> dict[str, Any]:
    """Integra os resultados dos requisitos D1 a D4."""

    estrutura = modelo["estrutura"]

    num_pontos = int(
        estrutura["num_pontos_V"]
    )

    vertices = set(range(num_pontos))

    relacao = construir_relacao_pai_filho(modelo)

    inversa = construir_relacao_inversa(relacao)

    dominio_imagem = calcular_dominio_imagem(
        relacao
    )

    matriz = (
        construir_matriz_adjacencia(
            relacao,
            num_pontos,
        )
        if gerar_matriz
        else None
    )

    return {
        "modelo": modelo["codigo_modelo"],
        "num_pontos": num_pontos,
        "num_pares": len(relacao),
        "vertices": vertices,

        "relacao": relacao,
        "lista_pares": gerar_lista_pares(relacao),

        "dominio_imagem": dominio_imagem,

        "matriz_adjacencia": matriz,

        "propriedades":
            analisar_propriedades_relacao(
                relacao,
                vertices,
            ),

        "relacao_inversa": inversa,

        "propriedades_inversa":
            analisar_propriedades_relacao(
                inversa,
                vertices,
            ),

        "funcao_pai":
            verificar_funcao_pai(
                relacao,
                vertices,
                entrada_id=0,
            ),
    }