"""
Módulo C1 — Técnicas de Contagem e Inclusão-Exclusão.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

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