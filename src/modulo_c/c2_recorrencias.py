"""
Módulo C2 — Relações de Recorrência.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from typing import Any


# ==============================================================================
# C2.1. Relação de Recorrência
# ==============================================================================


def calcular_segmentos_recorrencia(k: int) -> int:
    """
    Calcula e_k utilizando a recorrência:
    e_k = 2 * e_(k-1) + 1, com e_0 = 31.
    """

    if k < 0:
        raise ValueError("O índice k deve ser não negativo.")

    e = 31

    for _ in range(k):
        e = 2 * e + 1

    return e


# ==============================================================================
# C2.2. Resolução por Iteração
# ==============================================================================


def calcular_segmentos_iteracao(k: int) -> int:
    """
    Calcula e_k pela expressão obtida através
    da expansão sucessiva da recorrência.

    e_k = 31 * 2^k + (2^k - 1)
    """

    if k < 0:
        raise ValueError("O índice k deve ser não negativo.")

    return 31 * (2 ** k) + (2 ** k - 1)


# ==============================================================================
# C2.3. Equação Característica
# ==============================================================================


def calcular_segmentos_equacao_caracteristica(
    k: int,
) -> int:
    """
    Calcula e_k pela solução da equação característica.

    Solução homogênea: C * 2^k
    Solução particular: -1
    Condição inicial: C = 32

    e_k = 32 * 2^k - 1
    """

    if k < 0:
        raise ValueError("O índice k deve ser não negativo.")

    return 32 * (2 ** k) - 1


# ==============================================================================
# C2.4. Segunda Relação de Recorrência
# ==============================================================================


def calcular_bifurcacoes_recorrencia(k: int) -> int:
    """
    Calcula B_k utilizando a recorrência:
    B_k = 2 * B_(k-1) + 1, com B_0 = 15.
    """

    if k < 0:
        raise ValueError("O índice k deve ser não negativo.")

    B = 15

    for _ in range(k):
        B = 2 * B + 1

    return B


def calcular_bifurcacoes_formula_fechada(
    k: int,
) -> int:
    """
    Calcula B_k pela expressão fechada:
    B_k = 16 * 2^k - 1.
    """

    if k < 0:
        raise ValueError("O índice k deve ser não negativo.")

    return 16 * (2 ** k) - 1


# ==============================================================================
# Tabela Consolidada e Validação das Recorrências
# ==============================================================================


def gerar_tabela_recorrencias(
    modelos: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    Compara os resultados das recorrências e das
    expressões fechadas com os dados reais dos VTK.
    """

    modelos_ordenados = sorted(
        modelos,
        key=lambda modelo: modelo["estrutura"]["num_terminais_T"],
    )

    tabela: list[dict[str, Any]] = []

    for k, modelo in enumerate(modelos_ordenados):
        estrutura = modelo["estrutura"]

        T = estrutura["num_terminais_T"]
        B = estrutura["num_bifurcacoes_B"]
        V = estrutura["num_pontos_V"]
        E = estrutura["num_segmentos_E"]

        nterm_esperado = 16 * (2 ** k)

        e_recorrencia = calcular_segmentos_recorrencia(k)
        e_iteracao = calcular_segmentos_iteracao(k)

        e_caracteristica = (
            calcular_segmentos_equacao_caracteristica(k)
        )

        B_recorrencia = calcular_bifurcacoes_recorrencia(k)

        B_formula = (
            calcular_bifurcacoes_formula_fechada(k)
        )

        segmentos_confirmados = (
            E == e_recorrencia
            == e_iteracao
            == e_caracteristica
        )

        bifurcacoes_confirmadas = (
            B == B_recorrencia
            == B_formula
            == T - 1
        )

        tabela.append({
            "k": k,
            "modelo": modelo["codigo_modelo"],
            "Nterm": nterm_esperado,
            "T": T,
            "B": B,
            "V": V,
            "E": E,
            "e_recorrencia": e_recorrencia,
            "e_iteracao": e_iteracao,
            "e_caracteristica": e_caracteristica,
            "B_recorrencia": B_recorrencia,
            "B_formula_fechada": B_formula,
            "terminais_confirmados": T == nterm_esperado,
            "segmentos_confirmados": segmentos_confirmados,
            "bifurcacoes_confirmadas": bifurcacoes_confirmadas,
            "todas_confirmadas": (
                T == nterm_esperado
                and segmentos_confirmados
                and bifurcacoes_confirmadas
            ),
        })

    return tabela