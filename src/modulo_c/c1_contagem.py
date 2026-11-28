"""
Módulo C1 — Técnicas de Contagem e Inclusão-Exclusão.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from math import comb
from typing import Any


# ==============================================================================
# C1.1. Relações Estruturais entre T, B, |V| e |E|
# ==============================================================================


def analisar_relacoes_estruturais(
    modelo: dict[str, Any],
) -> dict[str, Any]:
    """
    Requisito C1.1: Verifica as relações estruturais entre
    terminais (T), bifurcações (B), pontos (V) e segmentos (E)
    utilizando os dados processados pelo Módulo A.
    """

    estrutura = modelo["estrutura"]

    T = int(estrutura["num_terminais_T"])
    B = int(estrutura["num_bifurcacoes_B"])
    V = int(estrutura["num_pontos_V"])
    E = int(estrutura["num_segmentos_E"])

    # Verificação das identidades estruturais
    relacoes = {
        "V_igual_1_mais_B_mais_T": V == 1 + B + T,
        "E_igual_V_menos_1": E == V - 1,
        "E_igual_1_mais_2B": E == 1 + 2 * B,
        "B_igual_T_menos_1": B == T - 1,
        "V_igual_2T": V == 2 * T,
        "E_igual_2T_menos_1": E == 2 * T - 1,
    }

    todas_confirmadas = all(relacoes.values())

    return {
        "modelo": modelo["codigo_modelo"],
        "T": T,
        "B": B,
        "V": V,
        "E": E,
        "relacoes": relacoes,
        "todas_confirmadas": todas_confirmadas,
    }


def gerar_tabela_relacoes_estruturais(
    modelos: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    Requisito C1.1: Gera uma tabela com as quantidades
    estruturais e as verificações para os modelos VTK.
    """

    tabela: list[dict[str, Any]] = []

    for modelo in modelos:
        resultado = analisar_relacoes_estruturais(modelo)
        tabela.append(resultado)

    return tabela

# ==============================================================================
# C1.2. Combinação de Terminais
# ==============================================================================


def calcular_combinacoes_terminais(
    modelo: dict[str, Any],
) -> dict[str, Any]:
    """
    Requisito C1.2: Calcula a quantidade de maneiras
    de escolher dois terminais distintos, sem considerar
    a ordem e sem repetição.
    """

    estrutura = modelo["estrutura"]
    T = int(estrutura["num_terminais_T"])

    # Combinação simples de T elementos tomados dois a dois
    quantidade = comb(T, 2)

    return {
        "modelo": modelo["codigo_modelo"],
        "T": T,
        "quantidade_escolhida": 2,
        "total_combinacoes": quantidade,
        "formula": "C(T, 2) = T * (T - 1) / 2",
    }

# ==============================================================================
# C1.3. Princípio Multiplicativo
# ==============================================================================


def calcular_pares_bifurcacao_terminal(
    modelo: dict[str, Any],
) -> dict[str, Any]:
    """
    Requisito C1.3: Calcula a quantidade de pares
    ordenados (bifurcação, terminal) utilizando
    o princípio multiplicativo.
    """

    estrutura = modelo["estrutura"]

    B = int(estrutura["num_bifurcacoes_B"])
    T = int(estrutura["num_terminais_T"])

    # Cardinalidade do produto cartesiano
    quantidade = B * T

    return {
        "modelo": modelo["codigo_modelo"],
        "B": B,
        "T": T,
        "total_pares": quantidade,
        "formula": "B * T",
    }

# ==============================================================================
# C1.4. Inclusão-Exclusão Geométrica
# ==============================================================================


def analisar_inclusao_exclusao(
    modelo: dict[str, Any],
) -> dict[str, Any]:
    """
    Requisito C1.4: Constrói conjuntos de segmentos
    utilizando as medianas dos raios e comprimentos 3D
    e verifica o princípio da inclusão-exclusão.
    """

    segmentos = modelo["segmentos"]
    estatisticas = modelo["estatisticas"]

    # Medianas calculadas pelo Módulo A
    raio_mediano = estatisticas["raio"]["mediana"]
    comprimento_mediano = estatisticas["comprimento_3d"]["mediana"]

    # Conjunto A: segmentos com raio >= mediana
    conjunto_A = {
        segmento["id"]
        for segmento in segmentos
        if segmento["raio"] >= raio_mediano
    }

    # Conjunto B: segmentos com comprimento >= mediana
    conjunto_B = {
        segmento["id"]
        for segmento in segmentos
        if segmento["comprimento_3d"] >= comprimento_mediano
    }

    # Operações entre conjuntos
    intersecao = conjunto_A & conjunto_B
    uniao = conjunto_A | conjunto_B

    # Cardinalidades
    cardinalidade_A = len(conjunto_A)
    cardinalidade_B = len(conjunto_B)
    cardinalidade_intersecao = len(intersecao)
    cardinalidade_uniao = len(uniao)

    # Princípio da inclusão-exclusão
    valor_formula = (
        cardinalidade_A
        + cardinalidade_B
        - cardinalidade_intersecao
    )

    inclusao_exclusao_confirmada = (
        cardinalidade_uniao == valor_formula
    )

    return {
        "modelo": modelo["codigo_modelo"],
        "total_segmentos": len(segmentos),
        "raio_mediano": raio_mediano,
        "comprimento_mediano": comprimento_mediano,
        "conjunto_A": conjunto_A,
        "conjunto_B": conjunto_B,
        "intersecao": intersecao,
        "uniao": uniao,
        "cardinalidade_A": cardinalidade_A,
        "cardinalidade_B": cardinalidade_B,
        "cardinalidade_intersecao": cardinalidade_intersecao,
        "cardinalidade_uniao": cardinalidade_uniao,
        "valor_formula": valor_formula,
        "inclusao_exclusao_confirmada": inclusao_exclusao_confirmada,
    }