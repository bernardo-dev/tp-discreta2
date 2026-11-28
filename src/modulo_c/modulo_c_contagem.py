"""
Módulo C — Integração de Contagem e Recorrências.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from src.modulo_a.modulo_a_vtk import processar_todos_modelos

from src.modulo_c.c1_contagem import (
    gerar_tabela_relacoes_estruturais,
    calcular_combinacoes_terminais,
    calcular_pares_bifurcacao_terminal,
    analisar_inclusao_exclusao,
)

from src.modulo_c.c2_recorrencias import (
    gerar_tabela_recorrencias,
)


# ==============================================================================
# Integração dos Requisitos C1 e C2
# ==============================================================================


def processar_modulo_c(
    pasta_modelos: str | Path = "dados_modelos3D/",
) -> dict[str, Any]:
    """
    Processa os seis modelos VTK e reúne os resultados
    dos requisitos C1.1 a C2.4.
    """

    modelos = processar_todos_modelos(pasta_modelos)

    modelos_por_T = {
        modelo["estrutura"]["num_terminais_T"]: modelo
        for modelo in modelos
    }

    relacoes_estruturais = (
        gerar_tabela_relacoes_estruturais(modelos)
    )

    combinacoes = []
    pares = []

    for T in (16, 128):
        modelo = modelos_por_T[T]

        combinacoes.append(
            calcular_combinacoes_terminais(modelo)
        )

        pares.append(
            calcular_pares_bifurcacao_terminal(modelo)
        )

    inclusao_exclusao = analisar_inclusao_exclusao(
        modelos_por_T[128]
    )

    recorrencias = gerar_tabela_recorrencias(modelos)

    return {
        "c11_relacoes_estruturais": relacoes_estruturais,
        "c12_combinacoes": combinacoes,
        "c13_pares": pares,
        "c14_inclusao_exclusao": inclusao_exclusao,
        "c2_recorrencias": recorrencias,
    }


# ==============================================================================
# Exportação dos Resultados
# ==============================================================================


def escrever_csv(
    caminho: Path,
    linhas: list[dict[str, Any]],
) -> Path:
    """Exporta uma tabela de resultados para CSV."""

    if not linhas:
        raise ValueError("A tabela de resultados está vazia.")

    caminho.parent.mkdir(parents=True, exist_ok=True)

    with caminho.open(
        "w",
        encoding="utf-8",
        newline="",
    ) as arquivo:

        escritor = csv.DictWriter(
            arquivo,
            fieldnames=list(linhas[0].keys()),
        )

        escritor.writeheader()
        escritor.writerows(linhas)

    return caminho


def exportar_resultados_modulo_c(
    resultado: dict[str, Any],
    pasta_saida: str | Path = "resultados",
) -> list[Path]:
    """Exporta os resultados dos requisitos C1 e C2."""

    pasta = Path(pasta_saida)
    arquivos = []

    # C1.1 — Relações estruturais
    linhas_estruturais = []

    for linha in resultado["c11_relacoes_estruturais"]:
        linha_csv = {
            chave: valor
            for chave, valor in linha.items()
            if chave != "relacoes"
        }

        linha_csv.update(linha["relacoes"])
        linhas_estruturais.append(linha_csv)

    arquivos.append(
        escrever_csv(
            pasta / "c11_relacoes_estruturais.csv",
            linhas_estruturais,
        )
    )

    # C1.2 — Combinações
    arquivos.append(
        escrever_csv(
            pasta / "c12_combinacoes_terminais.csv",
            resultado["c12_combinacoes"],
        )
    )

    # C1.3 — Princípio multiplicativo
    arquivos.append(
        escrever_csv(
            pasta / "c13_pares_bifurcacao_terminal.csv",
            resultado["c13_pares"],
        )
    )

    # C1.4 — Inclusão-exclusão
    inclusao = resultado["c14_inclusao_exclusao"]

    linha_inclusao = {
        chave: valor
        for chave, valor in inclusao.items()
        if not isinstance(valor, set)
    }

    arquivos.append(
        escrever_csv(
            pasta / "c14_inclusao_exclusao_Nterm128.csv",
            [linha_inclusao],
        )
    )

    # Identificação dos segmentos pertencentes aos conjuntos
    linhas_conjuntos = []

    for i in sorted(inclusao["uniao"]):
        linhas_conjuntos.append({
            "id_segmento": i,
            "pertence_A": i in inclusao["conjunto_A"],
            "pertence_B": i in inclusao["conjunto_B"],
            "pertence_intersecao": i in inclusao["intersecao"],
        })

    arquivos.append(
        escrever_csv(
            pasta / "c14_conjuntos_Nterm128.csv",
            linhas_conjuntos,
        )
    )

    # C2 — Recorrências
    arquivos.append(
        escrever_csv(
            pasta / "c2_recorrencias.csv",
            resultado["c2_recorrencias"],
        )
    )

    return arquivos


# ==============================================================================
# Execução pelo Terminal
# ==============================================================================


if __name__ == "__main__":
    resultado = processar_modulo_c()
    arquivos = exportar_resultados_modulo_c(resultado)

    print("Módulo C processado com sucesso!")

    for arquivo in arquivos:
        print(f"Arquivo exportado: {arquivo}")