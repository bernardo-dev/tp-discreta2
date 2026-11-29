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
    calcular_combinacoes_terminais,
    calcular_pares_bifurcacao_terminal,
    analisar_inclusao_exclusao,
)

from src.modulo_c.c2_recorrencias import (
    calcular_segmentos_recorrencia,
    calcular_segmentos_iteracao,
    calcular_segmentos_equacao_caracteristica,
    calcular_bifurcacoes_recorrencia,
    calcular_bifurcacoes_formula_fechada,
    gerar_tabela_recorrencias,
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

# ==============================================================================
# C1.2 — Combinação de Terminais
# ==============================================================================


@pytest.mark.parametrize(
    "nome_arquivo, esperado",
    [
        ("tree3D_Nterm016.vtk", 120),
        ("tree3D_Nterm128.vtk", 8128),
    ],
)
def test_c12_combinacoes_terminais(
    nome_arquivo: str,
    esperado: int,
) -> None:
    """
    Verifica a quantidade de combinações de dois
    terminais nos modelos solicitados.
    """

    pasta = obter_diretorio_modelos()
    modelo = processar_modelo_vtk(pasta / nome_arquivo)

    resultado = calcular_combinacoes_terminais(modelo)

    T = resultado["T"]

    assert resultado["total_combinacoes"] == esperado
    assert resultado["total_combinacoes"] == T * (T - 1) // 2

# ==============================================================================
# C1.3 — Princípio Multiplicativo
# ==============================================================================


@pytest.mark.parametrize(
    "nome_arquivo, esperado",
    [
        ("tree3D_Nterm016.vtk", 240),
        ("tree3D_Nterm128.vtk", 16256),
    ],
)
def test_c13_pares_bifurcacao_terminal(
    nome_arquivo: str,
    esperado: int,
) -> None:
    """
    Verifica a quantidade de pares ordenados
    (bifurcação, terminal).
    """

    pasta = obter_diretorio_modelos()
    modelo = processar_modelo_vtk(pasta / nome_arquivo)

    resultado = calcular_pares_bifurcacao_terminal(modelo)

    assert resultado["total_pares"] == esperado
    assert resultado["total_pares"] == resultado["B"] * resultado["T"]

# ==============================================================================
# C1.4 — Inclusão-Exclusão Geométrica
# ==============================================================================


def test_t5_inclusao_exclusao_nterm128() -> None:
    """
    Verifica o princípio da inclusão-exclusão
    utilizando os dados reais do Nterm128.
    """

    pasta = obter_diretorio_modelos()
    modelo = processar_modelo_vtk(
        pasta / "tree3D_Nterm128.vtk"
    )

    resultado = analisar_inclusao_exclusao(modelo)

    A = resultado["conjunto_A"]
    B = resultado["conjunto_B"]

    universo = {
        segmento["id"]
        for segmento in modelo["segmentos"]
    }

    assert resultado["total_segmentos"] == 255

    assert A.issubset(universo)
    assert B.issubset(universo)

    assert len(A) >= 128
    assert len(B) >= 128

    assert resultado["intersecao"] == A.intersection(B)
    assert resultado["uniao"] == A.union(B)

    assert len(A | B) == len(A) + len(B) - len(A & B)

    assert resultado["inclusao_exclusao_confirmada"] is True


def test_c14_inclusao_exclusao_caso_sintetico() -> None:
    """
    Verifica a construção dos conjuntos em um
    exemplo pequeno com resultados conhecidos.
    """

    modelo = {
        "codigo_modelo": "Sintetico",
        "segmentos": [
            {"id": 0, "raio": 1.0, "comprimento_3d": 4.0},
            {"id": 1, "raio": 2.0, "comprimento_3d": 3.0},
            {"id": 2, "raio": 3.0, "comprimento_3d": 1.0},
            {"id": 3, "raio": 4.0, "comprimento_3d": 2.0},
            {"id": 4, "raio": 5.0, "comprimento_3d": 5.0},
        ],
        "estatisticas": {
            "raio": {"mediana": 3.0},
            "comprimento_3d": {"mediana": 3.0},
        },
    }

    resultado = analisar_inclusao_exclusao(modelo)

    assert resultado["conjunto_A"] == {2, 3, 4}
    assert resultado["conjunto_B"] == {0, 1, 4}

    assert resultado["intersecao"] == {4}
    assert resultado["uniao"] == {0, 1, 2, 3, 4}

    assert resultado["cardinalidade_A"] == 3
    assert resultado["cardinalidade_B"] == 3
    assert resultado["cardinalidade_intersecao"] == 1
    assert resultado["cardinalidade_uniao"] == 5

    assert resultado["inclusao_exclusao_confirmada"] is True

# ==============================================================================
# C2.1, C2.2 e C2.3 — Recorrência de Segmentos
# ==============================================================================


@pytest.mark.parametrize(
    "k, esperado",
    [
        (0, 31),
        (1, 63),
        (2, 127),
        (3, 255),
        (4, 511),
        (5, 1023),
    ],
)
def test_c2_recorrencia_segmentos(
    k: int,
    esperado: int,
) -> None:
    """
    Verifica a recorrência e as soluções obtidas
    pelos dois métodos matemáticos.
    """

    assert calcular_segmentos_recorrencia(k) == esperado

    assert calcular_segmentos_iteracao(k) == esperado

    assert (
        calcular_segmentos_equacao_caracteristica(k)
        == esperado
    )


# ==============================================================================
# C2.4 — Recorrência de Bifurcações
# ==============================================================================


@pytest.mark.parametrize(
    "k, esperado",
    [
        (0, 15),
        (1, 31),
        (2, 63),
        (3, 127),
        (4, 255),
        (5, 511),
    ],
)
def test_c24_recorrencia_bifurcacoes(
    k: int,
    esperado: int,
) -> None:
    """
    Verifica a recorrência e a expressão fechada
    da quantidade de bifurcações.
    """

    assert calcular_bifurcacoes_recorrencia(k) == esperado

    assert (
        calcular_bifurcacoes_formula_fechada(k)
        == esperado
    )

    assert esperado == 16 * (2 ** k) - 1


# ==============================================================================
# T6 — Validação com os Seis Modelos VTK
# ==============================================================================


def test_t6_recorrencias_seis_modelos() -> None:
    """
    Verifica se as recorrências reproduzem
    os valores reais dos seis modelos VTK.
    """

    pasta = obter_diretorio_modelos()
    modelos = processar_todos_modelos(pasta)

    tabela = gerar_tabela_recorrencias(modelos)

    assert len(tabela) == 6

    for k, linha in enumerate(tabela):
        assert linha["k"] == k
        assert linha["terminais_confirmados"] is True
        assert linha["segmentos_confirmados"] is True
        assert linha["bifurcacoes_confirmadas"] is True
        assert linha["todas_confirmadas"] is True


# ==============================================================================
# Validação de Parâmetros Inválidos
# ==============================================================================


@pytest.mark.parametrize(
    "funcao",
    [
        calcular_segmentos_recorrencia,
        calcular_segmentos_iteracao,
        calcular_segmentos_equacao_caracteristica,
        calcular_bifurcacoes_recorrencia,
        calcular_bifurcacoes_formula_fechada,
    ],
)
def test_c2_indice_negativo(funcao) -> None:
    """
    Verifica se índices negativos são rejeitados.
    """

    with pytest.raises(ValueError):
        funcao(-1)