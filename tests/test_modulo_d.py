"""
Testes Automatizados — Módulo D.
Projeto: CCO Explorer
BCC102 — Matemática Discreta II — UFOP
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from src.modulo_a.modulo_a_vtk import (
    ARQUIVOS_MODELOS_VTK,
    processar_modelo_vtk,
    resolver_pasta_modelos,
)

from src.modulo_d.d1_d4_relacoes import (
    construir_relacao_pai_filho,
    analisar_propriedades_relacao,
    verificar_funcao_pai,
    analisar_relacoes_modelo,
)

from src.modulo_d.d5_d6_fechos_ordem import (
    construir_fecho_transitivo,
    construir_ordem_parcial,
    encontrar_pares_incomparaveis,
    consultar_ancestralidade,
    analisar_fecho_ordem,
    sao_congruentes,
    construir_relacao_equivalencia,
    analisar_equivalencia_modular,
)

def obter_diretorio_modelos() -> Path:

    caminho_env = os.environ.get(
        "CCO_DADOS_DIR",
        os.environ.get(
            "VTK_DATA_DIR",
            "dados_modelos3D/",
        ),
    )

    return resolver_pasta_modelos(caminho_env)


@pytest.fixture
def modelo_nterm016():

    pasta = obter_diretorio_modelos()

    return processar_modelo_vtk(
        pasta / "tree3D_Nterm016.vtk"
    )


# ==========================================================
# D1 — Relação pai-filho
# ==========================================================

def test_d1_relacao_pai_filho(modelo_nterm016):

    resultado = analisar_relacoes_modelo(
        modelo_nterm016
    )

    R = resultado["relacao"]

    assert len(R) == 31

    assert all(
        (seg["u"], seg["v"]) in R
        for seg in modelo_nterm016["segmentos"]
    )


def test_d1_dominio_imagem(modelo_nterm016):

    resultado = analisar_relacoes_modelo(
        modelo_nterm016
    )

    dados = resultado["dominio_imagem"]

    assert dados["cardinalidade_dominio"] == 16
    assert dados["cardinalidade_imagem"] == 31

    assert 0 in dados["dominio"]
    assert 0 not in dados["imagem"]

    assert dados["imagem"] == set(range(1, 32))


# ==========================================================
# D2 — Matriz de adjacência (T3)
# ==========================================================

def test_t3_matriz_adjacencia(modelo_nterm016):

    resultado = analisar_relacoes_modelo(
        modelo_nterm016,
        gerar_matriz=True,
    )

    matriz = resultado["matriz_adjacencia"]

    R = resultado["relacao"]

    assert len(matriz) == 32

    assert all(
        len(linha) == 32
        for linha in matriz
    )

    assert sum(
        sum(linha)
        for linha in matriz
    ) == 31

    for u in range(32):

        for v in range(32):

            assert matriz[u][v] == int(
                (u, v) in R
            )


# ==========================================================
# D3 — Propriedades
# ==========================================================

def test_d3_propriedades(modelo_nterm016):

    resultado = analisar_relacoes_modelo(
        modelo_nterm016
    )

    propriedades = resultado["propriedades"]

    assert propriedades["reflexiva"] is False
    assert propriedades["simetrica"] is False
    assert propriedades["antissimetrica"] is True
    assert propriedades["transitiva"] is False


def test_d3_contraexemplos(modelo_nterm016):

    resultado = analisar_relacoes_modelo(
        modelo_nterm016
    )

    R = resultado["relacao"]
    props = resultado["propriedades"]

    par = props["contraexemplo_reflexividade"]

    assert par not in R

    u, v = props["contraexemplo_simetria"]

    assert (u, v) in R
    assert (v, u) not in R

    u, v, w = props["contraexemplo_transitividade"]

    assert (u, v) in R
    assert (v, w) in R
    assert (u, w) not in R

    assert props[
        "contraexemplo_antissimetria"
    ] is None


def test_d3_relacao_inversa(modelo_nterm016):

    resultado = analisar_relacoes_modelo(
        modelo_nterm016
    )

    R = resultado["relacao"]
    inversa = resultado["relacao_inversa"]

    assert len(inversa) == len(R)

    assert inversa == {
        (v, u) for u, v in R
    }

    props = resultado["propriedades_inversa"]

    assert props["reflexiva"] is False
    assert props["simetrica"] is False
    assert props["antissimetrica"] is True
    assert props["transitiva"] is False


# ==========================================================
# D4 — Função pai nos seis modelos
# ==========================================================

@pytest.mark.parametrize(
    "nome_arquivo",
    ARQUIVOS_MODELOS_VTK,
)
def test_d4_funcao_pai(nome_arquivo):

    pasta = obter_diretorio_modelos()

    modelo = processar_modelo_vtk(
        pasta / nome_arquivo
    )

    resultado = analisar_relacoes_modelo(modelo)

    dados = resultado["funcao_pai"]

    assert dados["funcao_valida"] is True

    assert dados["entrada_sem_pai"] is True

    assert dados["vertices_sem_pai"] == []

    assert dados[
        "vertices_com_multiplos_pais"
    ] == {}

    assert len(dados["funcao_pai"]) == (
        resultado["num_pontos"] - 1
    )

    for filho, pai in dados["funcao_pai"].items():

        assert (pai, filho) in resultado["relacao"]


# ==========================================================
# Casos sintéticos
# ==========================================================

def test_d3_relacao_identidade():

    V = {0, 1, 2}

    R = {(0, 0), (1, 1), (2, 2)}

    resultado = analisar_propriedades_relacao(R, V)

    assert resultado["reflexiva"] is True
    assert resultado["simetrica"] is True
    assert resultado["antissimetrica"] is True
    assert resultado["transitiva"] is True


def test_d4_detecta_multiplos_pais():

    V = {0, 1, 2}

    R = {(0, 1), (0, 2), (1, 2)}

    resultado = verificar_funcao_pai(R, V)

    assert resultado["funcao_valida"] is False

    assert resultado[
        "vertices_com_multiplos_pais"
    ] == {2: [0, 1]}


def test_d4_detecta_vertice_sem_pai():

    V = {0, 1, 2}

    R = {(0, 1)}

    resultado = verificar_funcao_pai(R, V)

    assert resultado["funcao_valida"] is False

    assert resultado["vertices_sem_pai"] == [2]

# ==========================================================
# D5 — Fecho transitivo e ordem parcial
# ==========================================================

def test_d5_fecho_transitivo_sintetico():

    R = {
        (0, 1),
        (1, 2),
        (1, 3),
        (2, 4),
    }

    esperado = R | {
        (0, 2),
        (0, 3),
        (0, 4),
        (1, 4),
    }

    fecho = construir_fecho_transitivo(R)

    assert fecho == esperado


def test_t4_ancestralidade_indireta(
    modelo_nterm016,
):

    resultado = analisar_fecho_ordem(
        modelo_nterm016
    )

    R = resultado["relacao"]
    fecho = resultado["fecho_transitivo"]

    assert R.issubset(fecho)

    assert len(fecho) > len(R)

    assert resultado["num_pares_indiretos"] > 0

    # Verifica caminhos de dois segmentos reais.

    caminhos_indiretos = {
        (u, w)
        for u, v in R
        for x, w in R
        if v == x and (u, w) not in R
    }

    assert caminhos_indiretos

    assert caminhos_indiretos.issubset(fecho)

    # Verifica todos os caminhos pela função pai.

    pais = {v: u for u, v in R}
    esperado = set()

    for v in resultado["vertices"]:

        atual = v
        visitados = {v}

        while atual in pais:

            pai = pais[atual]

            assert pai not in visitados

            esperado.add((pai, v))
            visitados.add(pai)

            atual = pai

    assert fecho == esperado


def test_d5_propriedades_fecho(
    modelo_nterm016,
):

    resultado = analisar_fecho_ordem(
        modelo_nterm016
    )

    propriedades = resultado[
        "propriedades_fecho"
    ]

    assert propriedades["reflexiva"] is False
    assert propriedades["simetrica"] is False
    assert propriedades["antissimetrica"] is True
    assert propriedades["transitiva"] is True

    assert resultado["fecho_irreflexivo"] is True


def test_d5_ordem_parcial(
    modelo_nterm016,
):

    resultado = analisar_fecho_ordem(
        modelo_nterm016
    )

    ordem = resultado["ordem_parcial"]

    V = resultado["vertices"]

    fecho = resultado["fecho_transitivo"]

    assert ordem == fecho | {
        (v, v) for v in V
    }

    assert len(ordem) == len(fecho) + 32

    propriedades = resultado[
        "propriedades_ordem"
    ]

    assert propriedades["reflexiva"] is True
    assert propriedades["antissimetrica"] is True
    assert propriedades["transitiva"] is True

    assert resultado["ordem_parcial_valida"] is True


def test_d5_pares_incomparaveis(
    modelo_nterm016,
):

    resultado = analisar_fecho_ordem(
        modelo_nterm016
    )

    ordem = resultado["ordem_parcial"]

    incomparaveis = resultado[
        "pares_incomparaveis"
    ]

    assert incomparaveis

    assert resultado["ordem_total"] is False

    for u, v in incomparaveis:

        assert u != v
        assert (u, v) not in ordem
        assert (v, u) not in ordem


def test_d5_consulta_ponto_entrada(
    modelo_nterm016,
):

    resultado = analisar_fecho_ordem(
        modelo_nterm016
    )

    consulta = consultar_ancestralidade(
        0,
        resultado["fecho_transitivo"],
        resultado["vertices"],
    )

    assert consulta["ancestrais"] == []

    assert consulta["descendentes"] == list(
        range(1, 32)
    )

    assert consulta["incomparaveis"] == []


def test_d5_consulta_ponto_invalido(
    modelo_nterm016,
):

    resultado = analisar_fecho_ordem(
        modelo_nterm016
    )

    with pytest.raises(ValueError):

        consultar_ancestralidade(
            999,
            resultado["fecho_transitivo"],
            resultado["vertices"],
        )


def test_d5_fecho_detecta_ciclo():

    R = {
        (0, 1),
        (1, 0),
    }

    fecho = construir_fecho_transitivo(R)

    assert (0, 0) in fecho
    assert (1, 1) in fecho

    ordem = construir_ordem_parcial(
        fecho,
        {0, 1},
    )

    propriedades = analisar_propriedades_relacao(
        ordem,
        {0, 1},
    )

    assert propriedades["antissimetrica"] is False


# ==========================================================
# D6 — Equivalência modular
# ==========================================================

@pytest.fixture
def modelo_nterm128():

    pasta = obter_diretorio_modelos()

    return processar_modelo_vtk(
        pasta / "tree3D_Nterm128.vtk"
    )


@pytest.mark.parametrize(
    "i, j, esperado",
    [
        (0, 7, True),
        (1, 8, True),
        (7, 0, True),
        (14, 14, True),
        (0, 1, False),
        (3, 10, True),
        (254, 2, True),
    ],
)
def test_d6_congruencia(i, j, esperado):

    assert sao_congruentes(i, j, 7) == esperado


def test_d6_equivalencia_modular(
    modelo_nterm128,
):

    resultado = analisar_equivalencia_modular(
        modelo_nterm128
    )

    assert resultado["reflexiva"] is True
    assert resultado["simetrica"] is True
    assert resultado["transitiva"] is True

    assert resultado["equivalencia_valida"] is True

    assert resultado["total_segmentos"] == 255

    assert resultado["num_classes_nao_vazias"] == 7

    assert resultado["num_pares_equivalencia"] == 9291


def test_d6_classes_correspondem_b0(
    modelo_nterm128,
):

    resultado = analisar_equivalencia_modular(
        modelo_nterm128
    )

    classes = resultado["classes_equivalencia"]

    assert resultado["correspondencia_b0"] is True

    assert classes == resultado["classes_b0"]

    assert [
        len(classes[j])
        for j in range(7)
    ] == [37, 37, 37, 36, 36, 36, 36]

    assert set.union(
        *classes.values()
    ) == set(range(255))

    for j, classe in classes.items():

        assert all(
            i % 7 == j
            for i in classe
        )

        for k, outra_classe in classes.items():

            if j != k:

                assert classe.isdisjoint(
                    outra_classe
                )


def test_d6_equivalencia_sintetica():

    S = {0, 1, 2, 7, 8, 14}

    R = construir_relacao_equivalencia(S, 7)

    propriedades = analisar_propriedades_relacao(
        R,
        S,
    )

    assert propriedades["reflexiva"] is True
    assert propriedades["simetrica"] is True
    assert propriedades["transitiva"] is True

    assert propriedades["antissimetrica"] is False

    assert len(R) == 14


def test_d6_modulo_invalido():

    with pytest.raises(ValueError):

        sao_congruentes(1, 2, 0)

    with pytest.raises(ValueError):

        construir_relacao_equivalencia(
            {0, 1},
            -7,
        )