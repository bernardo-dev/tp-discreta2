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