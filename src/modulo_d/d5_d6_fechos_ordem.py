"""
D5 e D6 — Fecho Transitivo, Ordem Parcial
e Relação de Equivalência Modular.

Projeto: CCO Explorer
BCC102 — Matemática Discreta II — UFOP
"""

from __future__ import annotations

from typing import Any

from src.modulo_d.d1_d4_relacoes import (
    construir_relacao_pai_filho,
    analisar_propriedades_relacao,
)

from src.modulo_b.b0_1_agrupamento_modular import (
    agrupar_segmentos_por_modulo,
)


# ==========================================================
# D5 — Fecho transitivo
# ==========================================================

def construir_fecho_transitivo(
    relacao: set[tuple[int, int]],
) -> set[tuple[int, int]]:
    """
    Constrói R+ por composição sucessiva de pares.

    Se (u, v) e (v, w) pertencem ao fecho,
    acrescenta (u, w).

    O procedimento termina quando nenhum
    novo par pode ser acrescentado.
    """

    fecho = set(relacao)

    while True:

        novos_pares = {
            (u, w)
            for u, v in fecho
            for x, w in fecho
            if v == x
        }

        novos_pares -= fecho

        if not novos_pares:
            break

        fecho.update(novos_pares)

    return fecho


def construir_ordem_parcial(
    fecho_transitivo: set[tuple[int, int]],
    vertices: set[int],
) -> set[tuple[int, int]]:
    """
    Constrói a relação de ancestralidade
    reflexiva: R+ unida à diagonal de V.
    """

    diagonal = {
        (v, v)
        for v in vertices
    }

    return fecho_transitivo | diagonal


def encontrar_pares_incomparaveis(
    ordem: set[tuple[int, int]],
    vertices: set[int],
) -> list[tuple[int, int]]:
    """
    Identifica pares distintos de pontos
    que não são comparáveis pela ordem.
    """

    incomparaveis = []

    for u in sorted(vertices):

        for v in sorted(vertices):

            if u >= v:
                continue

            if (
                (u, v) not in ordem
                and (v, u) not in ordem
            ):
                incomparaveis.append((u, v))

    return incomparaveis


def consultar_ancestralidade(
    ponto_id: int,
    fecho_transitivo: set[tuple[int, int]],
    vertices: set[int],
) -> dict[str, Any]:
    """
    Consulta os ancestrais e descendentes
    estritos de um ponto selecionado.
    """

    if ponto_id not in vertices:
        raise ValueError(
            f"Ponto inexistente: {ponto_id}"
        )

    ancestrais = {
        u
        for u, v in fecho_transitivo
        if v == ponto_id and u != ponto_id
    }

    descendentes = {
        v
        for u, v in fecho_transitivo
        if u == ponto_id and v != ponto_id
    }

    incomparaveis = (
        vertices
        - ancestrais
        - descendentes
        - {ponto_id}
    )

    return {
        "ponto_id": ponto_id,
        "ancestrais": sorted(ancestrais),
        "descendentes": sorted(descendentes),
        "incomparaveis": sorted(incomparaveis),
        "total_ancestrais": len(ancestrais),
        "total_descendentes": len(descendentes),
        "total_incomparaveis": len(incomparaveis),
    }


def analisar_fecho_ordem(
    modelo: dict[str, Any],
) -> dict[str, Any]:
    """
    Integra a análise do requisito D5.
    """

    num_pontos = int(
        modelo["estrutura"]["num_pontos_V"]
    )

    vertices = set(range(num_pontos))

    relacao = construir_relacao_pai_filho(modelo)

    fecho = construir_fecho_transitivo(relacao)

    ordem = construir_ordem_parcial(
        fecho,
        vertices,
    )

    ancestralidade_indireta = fecho - relacao

    propriedades_fecho = (
        analisar_propriedades_relacao(
            fecho,
            vertices,
        )
    )

    propriedades_ordem = (
        analisar_propriedades_relacao(
            ordem,
            vertices,
        )
    )

    ordem_parcial_valida = all([
        propriedades_ordem["reflexiva"],
        propriedades_ordem["antissimetrica"],
        propriedades_ordem["transitiva"],
    ])

    pares_incomparaveis = (
        encontrar_pares_incomparaveis(
            ordem,
            vertices,
        )
    )

    ordem_total = (
        ordem_parcial_valida
        and not pares_incomparaveis
    )

    fecho_irreflexivo = all(
        (v, v) not in fecho
        for v in vertices
    )

    return {
        "modelo": modelo["codigo_modelo"],
        "vertices": vertices,
        "relacao": relacao,
        "fecho_transitivo": fecho,
        "ordem_parcial": ordem,

        "ancestralidade_indireta":
            ancestralidade_indireta,

        "num_pares_relacao": len(relacao),
        "num_pares_fecho": len(fecho),
        "num_pares_ordem": len(ordem),

        "num_pares_indiretos":
            len(ancestralidade_indireta),

        "exemplos_ancestralidade_indireta":
            sorted(ancestralidade_indireta)[:10],

        "propriedades_fecho":
            propriedades_fecho,

        "propriedades_ordem":
            propriedades_ordem,

        "fecho_irreflexivo":
            fecho_irreflexivo,

        "ordem_parcial_valida":
            ordem_parcial_valida,

        "ordem_total": ordem_total,

        "pares_incomparaveis":
            pares_incomparaveis,

        "num_pares_incomparaveis":
            len(pares_incomparaveis),

        "exemplos_incomparaveis":
            pares_incomparaveis[:10],
    }


# ==========================================================
# D6 — Relação de equivalência modular
# ==========================================================

def sao_congruentes(
    i: int,
    j: int,
    m: int = 7,
) -> bool:
    """
    Verifica se i e j são congruentes módulo m.

    i ~ j se, e somente se, m divide (i - j).
    """

    if m <= 0:
        raise ValueError(
            "O módulo deve ser positivo."
        )

    return (i - j) % m == 0


def construir_relacao_equivalencia(
    identificadores: set[int],
    m: int = 7,
) -> set[tuple[int, int]]:
    """
    Constrói a relação de equivalência modular
    sobre os identificadores dos segmentos.
    """

    if m <= 0:
        raise ValueError(
            "O módulo deve ser positivo."
        )

    return {
        (i, j)
        for i in identificadores
        for j in identificadores
        if sao_congruentes(i, j, m)
    }


def analisar_equivalencia_modular(
    modelo: dict[str, Any],
    m: int = 7,
) -> dict[str, Any]:
    """
    Integra a relação de equivalência modular
    com as classes construídas no Módulo B0.
    """

    segmentos = modelo["segmentos"]

    identificadores = {
        int(seg["id"])
        for seg in segmentos
    }

    relacao = construir_relacao_equivalencia(
        identificadores,
        m,
    )

    # Reaproveitamento da implementação do Módulo B.

    agrupamento_b0 = agrupar_segmentos_por_modulo(
        segmentos,
        m=m,
    )

    classes_b0 = agrupamento_b0[
        "classes_conjuntos"
    ]

    # Classes obtidas diretamente pela relação.

    classes_equivalencia = {}

    for resto in range(m):

        classes_equivalencia[resto] = {
            j
            for j in identificadores
            if (resto, j) in relacao
        }

        # Permite também conjuntos sem o
        # representante canônico presente.
        if resto not in identificadores:

            classes_equivalencia[resto] = {
                j
                for j in identificadores
                if sao_congruentes(j, resto, m)
            }

    correspondencia_b0 = (
        classes_equivalencia == classes_b0
    )

    # Reflexividade: (i, i) pertence à relação.

    reflexiva = all(
        (i, i) in relacao
        for i in identificadores
    )

    # Simetria: (i, j) implica (j, i).

    simetrica = all(
        (j, i) in relacao
        for i, j in relacao
    )

    # Transitividade: os pares da relação
    # devem coincidir com os produtos
    # cartesianos das classes de resíduos.

    pares_das_classes = {
        (i, j)
        for classe in classes_equivalencia.values()
        for i in classe
        for j in classe
    }

    transitiva = (
        relacao == pares_das_classes
    )

    equivalencia_valida = all([
        reflexiva,
        simetrica,
        transitiva,
    ])

    tabela_classes = [
        {
            "classe": f"C_{resto}",
            "resto": resto,
            "cardinalidade": len(classe),
            "identificadores": sorted(classe),
        }
        for resto, classe
        in classes_equivalencia.items()
    ]

    return {
        "modelo": modelo["codigo_modelo"],
        "modulo_m": m,
        "identificadores": identificadores,
        "total_segmentos": len(identificadores),

        "relacao_equivalencia": relacao,
        "num_pares_equivalencia": len(relacao),

        "classes_equivalencia":
            classes_equivalencia,

        "classes_b0": classes_b0,
        "tabela_classes": tabela_classes,

        "num_classes_nao_vazias": sum(
            bool(classe)
            for classe in classes_equivalencia.values()
        ),

        "reflexiva": reflexiva,
        "simetrica": simetrica,
        "transitiva": transitiva,

        "equivalencia_valida":
            equivalencia_valida,

        "correspondencia_b0":
            correspondencia_b0,
    }