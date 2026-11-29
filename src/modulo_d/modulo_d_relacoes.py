"""
Integração Matemática e Exportação CSV — Módulo D.

Projeto: CCO Explorer
BCC102 — Matemática Discreta II — UFOP
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from src.modulo_a.modulo_a_vtk import (
    processar_todos_modelos,
)

from src.modulo_d.d1_d4_relacoes import (
    analisar_relacoes_modelo,
)

from src.modulo_d.d5_d6_fechos_ordem import (
    analisar_fecho_ordem,
    analisar_equivalencia_modular,
)


def processar_modulo_d(
    pasta_modelos="dados_modelos3D/",
) -> dict[str, Any]:
    """Integra os requisitos D1 a D6."""

    modelos = processar_todos_modelos(pasta_modelos)

    modelos_por_t = {
        modelo["estrutura"]["num_terminais_T"]: modelo
        for modelo in modelos
    }

    modelo016 = modelos_por_t[16]
    modelo128 = modelos_por_t[128]

    relacoes = [
        analisar_relacoes_modelo(
            modelo,
            gerar_matriz=(
                modelo["estrutura"]["num_terminais_T"] == 16
            ),
        )
        for modelo in modelos
    ]

    return {
        "modelos": modelos,
        "modelo016": modelo016,
        "modelo128": modelo128,
        "d1_d4": relacoes,
        "d5": analisar_fecho_ordem(modelo016),
        "d6": analisar_equivalencia_modular(modelo128),
    }


def exportar_csv(
    caminho: Path,
    cabecalho,
    linhas,
) -> Path:
    """Exporta uma tabela em formato CSV."""

    caminho.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with caminho.open(
        "w",
        encoding="utf-8",
        newline="",
    ) as arquivo:

        escritor = csv.writer(arquivo)
        escritor.writerow(cabecalho)
        escritor.writerows(linhas)

    return caminho


def exportar_resultados_modulo_d(
    resultado: dict[str, Any],
    pasta_saida="resultados",
) -> list[Path]:
    """Exporta os resultados matemáticos de D1 a D6."""

    pasta = Path(pasta_saida)
    arquivos = []

    d5 = resultado["d5"]
    d6 = resultado["d6"]

    # D1 — Relação pai-filho dos seis modelos.

    linhas_relacoes = []

    for modelo, dados in zip(
        resultado["modelos"],
        resultado["d1_d4"],
    ):
        for u, v in sorted(dados["relacao"]):
            linhas_relacoes.append(
                [modelo["codigo_modelo"], u, v]
            )

    arquivos.append(
        exportar_csv(
            pasta / "d1_relacoes_pai_filho.csv",
            ["modelo", "u", "v"],
            linhas_relacoes,
        )
    )

    # D2 — Matriz de adjacência Nterm016.

    dados016 = next(
        dados
        for dados in resultado["d1_d4"]
        if dados["num_pontos"] == 32
    )

    matriz = dados016["matriz_adjacencia"]

    arquivos.append(
        exportar_csv(
            pasta / "d2_matriz_adjacencia_Nterm016.csv",
            ["u/v"] + list(range(32)),
            [
                [u] + list(linha)
                for u, linha in enumerate(matriz)
            ],
        )
    )

    # D3 — Propriedades das relações.

    propriedades = [
        "reflexiva",
        "simetrica",
        "antissimetrica",
        "transitiva",
    ]

    linhas_propriedades = []

    for modelo, dados in zip(
        resultado["modelos"],
        resultado["d1_d4"],
    ):
        for tipo, chave in [
            ("R", "propriedades"),
            ("R_inversa", "propriedades_inversa"),
        ]:
            props = dados[chave]

            linhas_propriedades.append(
                [modelo["codigo_modelo"], tipo]
                + [props[p] for p in propriedades]
            )

    arquivos.append(
        exportar_csv(
            pasta / "d3_propriedades_relacoes.csv",
            ["modelo", "relacao"] + propriedades,
            linhas_propriedades,
        )
    )

    # D4 — Função pai.

    linhas_pais = []

    for modelo, dados in zip(
        resultado["modelos"],
        resultado["d1_d4"],
    ):
        funcao = dados["funcao_pai"]["funcao_pai"]

        for filho, pai in sorted(funcao.items()):
            linhas_pais.append(
                [modelo["codigo_modelo"], filho, pai]
            )

    arquivos.append(
        exportar_csv(
            pasta / "d4_funcao_pai.csv",
            ["modelo", "filho", "pai"],
            linhas_pais,
        )
    )

    # D5 — Fecho transitivo.

    arquivos.append(
        exportar_csv(
            pasta / "d5_fecho_transitivo_Nterm016.csv",
            ["ancestral", "descendente", "tipo"],
            [
                [
                    u,
                    v,
                    "Direta"
                    if (u, v) in d5["relacao"]
                    else "Indireta",
                ]
                for u, v in sorted(
                    d5["fecho_transitivo"]
                )
            ],
        )
    )

    # D5 — Ordem parcial.

    arquivos.append(
        exportar_csv(
            pasta / "d5_ordem_parcial_Nterm016.csv",
            ["u", "v"],
            sorted(d5["ordem_parcial"]),
        )
    )

    # D5 — Pares incomparáveis.

    arquivos.append(
        exportar_csv(
            pasta / "d5_pares_incomparaveis_Nterm016.csv",
            ["u", "v"],
            d5["pares_incomparaveis"],
        )
    )

    # D6 — Classes de equivalência.

    arquivos.append(
        exportar_csv(
            pasta / "d6_classes_equivalencia_Nterm128.csv",
            [
                "classe",
                "resto",
                "cardinalidade",
                "identificadores",
            ],
            [
                [
                    classe["classe"],
                    classe["resto"],
                    classe["cardinalidade"],
                    " ".join(
                        map(str, classe["identificadores"])
                    ),
                ]
                for classe in d6["tabela_classes"]
            ],
        )
    )

    # D6 — Relação de equivalência.

    arquivos.append(
        exportar_csv(
            pasta / "d6_relacao_equivalencia_Nterm128.csv",
            ["i", "j"],
            sorted(d6["relacao_equivalencia"]),
        )
    )

    return arquivos


def main() -> None:
    resultado = processar_modulo_d()
    arquivos = exportar_resultados_modulo_d(resultado)

    print("\n=== CCO Explorer — Módulo D ===")

    print("\nD5 — Fecho transitivo e ordem parcial")
    print("Pares de R:", resultado["d5"]["num_pares_relacao"])
    print("Pares de R+:", resultado["d5"]["num_pares_fecho"])
    print("Ordem parcial:", resultado["d5"]["ordem_parcial_valida"])

    print("\nD6 — Equivalência modular")
    print("Equivalência válida:", resultado["d6"]["equivalencia_valida"])
    print("Correspondência B0:", resultado["d6"]["correspondencia_b0"])

    print("\nArquivos exportados:")

    for arquivo in arquivos:
        print(f" - {arquivo}")


if __name__ == "__main__":
    main()