"""
Testes Automatizados com Pytest — Módulo C (CCO Explorer).
Disciplina: BCC102 — Matemática Discreta II (UFOP)
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from src.modulo_a.modulo_a_vtk import (
    ARQUIVOS_MODELOS_VTK,
    processar_modelo_vtk,
    processar_todos_modelos,
    resolver_pasta_modelos,
)

from src.modulo_c.c1_contagem import (
    analisar_relacoes_estruturais,
    gerar_tabela_relacoes_estruturais,
)


def obter_diretorio_modelos() -> Path:
    """
    Obtém o diretório dos modelos VTK.
    """
    caminho_env = os.environ.get(
        "CCO_DADOS_DIR",
        os.environ.get("VTK_DATA_DIR", "dados_modelos3D/"),
    )

    return resolver_pasta_modelos(caminho_env)


# ==============================================================================
# C1.1 — Verificação das Relações Estruturais
# ==============================================================================


@pytest.mark.parametrize("nome_arquivo", ARQUIVOS_MODELOS_VTK)
def test_c11_relacoes_estruturais(nome_arquivo: str) -> None:
    """
    Verifica as identidades estruturais em cada um
    dos seis modelos VTK.
    """

    pasta = obter_diretorio_modelos()
    modelo = processar_modelo_vtk(pasta / nome_arquivo)

    resultado = analisar_relacoes_estruturais(modelo)

    T = resultado["T"]
    B = resultado["B"]
    V = resultado["V"]
    E = resultado["E"]

    assert V == 1 + B + T
    assert E == V - 1
    assert E == 1 + 2 * B
    assert B == T - 1
    assert V == 2 * T
    assert E == 2 * T - 1

    assert resultado["todas_confirmadas"] is True


def test_c11_tabela_consolidada() -> None:
    """
    Verifica se a tabela contém os seis modelos
    e se todas as relações foram confirmadas.
    """

    pasta = obter_diretorio_modelos()
    modelos = processar_todos_modelos(pasta)

    tabela = gerar_tabela_relacoes_estruturais(modelos)

    assert len(tabela) == 6

    for linha in tabela:
        assert linha["todas_confirmadas"] is True


def test_c11_detecta_inconsistencia() -> None:
    """
    Verifica se a função identifica uma estrutura
    com contagens inconsistentes.
    """

    modelo = {
        "codigo_modelo": "Sintetico",
        "estrutura": {
            "num_terminais_T": 4,
            "num_bifurcacoes_B": 3,
            "num_pontos_V": 8,
            "num_segmentos_E": 6,
        },
    }

    resultado = analisar_relacoes_estruturais(modelo)

    assert resultado["todas_confirmadas"] is False
    assert resultado["relacoes"]["E_igual_V_menos_1"] is False