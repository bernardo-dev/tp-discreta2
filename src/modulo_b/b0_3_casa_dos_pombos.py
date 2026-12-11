# Modulo B0.3 - Principio da Casa dos Pombos Generalizado (PCP)
# Feito por Bernardo Sant' Anna Costa

from __future__ import annotations

import math
from typing import Any

# B0.3 - Principio da Casa dos Pombos Generalizado (PCP)


# Requisito B0.3 - aplica o Principio da Casa dos Pombos Generalizado nas classes modulo m:
# pombos = N = |E| segmentos, gavetas = m restos possiveis {0, ..., m - 1}
# calcula o limite inferior teorico ceil(N / m) e confere nos dados reais se max |C_j| >= ceil(N / m)
def analisar_principio_casa_dos_pombos(
    agrupamento: dict[str, Any],
) -> dict[str, Any]:
    # extrai o numero de gavetas (m), de pombos (|E|) e a tabela das classes
    m = int(agrupamento["modulo_m"])
    n_pombos = int(agrupamento["total_segmentos"])
    tabela_classes: list[dict[str, Any]] = agrupamento["tabela_classes"]

    # calcula o limite inferior do PCP (teto de N / m) e o quociente/resto da divisao euclidiana
    limite_inferior_pcp = math.ceil(n_pombos / m) if n_pombos > 0 else 0
    quociente_euclidiano = n_pombos // m
    resto_euclidiano = n_pombos % m

    cardinalidades: dict[str, int] = {}
    max_observado = 0
    min_observado = n_pombos if n_pombos > 0 else 0

    # percorre as classes para encontrar a maior e a menor quantidade observada
    for item in tabela_classes:
        rotulo = str(item["classe"])
        qtd = int(item["quantidade"])
        cardinalidades[rotulo] = qtd
        if qtd > max_observado:
            max_observado = qtd
        if qtd < min_observado:
            min_observado = qtd

    classes_no_limite: list[str] = []
    classes_abaixo_limite: list[str] = []
    detalhamento_classes: list[dict[str, Any]] = []

    # separa quais classes atingem ou superam o limite teorico do PCP e quais ficam abaixo
    for item in tabela_classes:
        rotulo = str(item["classe"])
        qtd = int(item["quantidade"])
        atinge_limite = qtd >= limite_inferior_pcp
        if atinge_limite:
            classes_no_limite.append(rotulo)
        else:
            classes_abaixo_limite.append(rotulo)

        detalhamento_classes.append(
            {
                "classe": rotulo,
                "resto_j": int(item["resto_j"]),
                "quantidade": qtd,
                "limite_pcp": limite_inferior_pcp,
                "atinge_ou_supera_pcp": atinge_limite,
            }
        )

    # confirma a desigualdade principal do PCP: max |C_j| >= ceil(N / m)
    desigualdade_confirmada = max_observado >= limite_inferior_pcp

    # monta o texto explicativo relacionando o PCP com os numeros reais do modelo
    explicacao = (
        f"Ao distribuir N = |E| = {n_pombos} segmentos (pombos) em m = {m} "
        f"classes de resíduos (gavetas), o Princípio da Casa dos Pombos "
        f"Generalizado garante que ao menos uma classe contém pelo menos "
        f"ceil({n_pombos}/{m}) = {limite_inferior_pcp} segmentos. "
        f"Pela Divisão Euclidiana ({n_pombos} = {m} * {quociente_euclidiano} + {resto_euclidiano}), "
        f"observam-se {len(classes_no_limite)} classe(s) com {max_observado} segmentos "
        f"({', '.join(classes_no_limite)}) e {len(classes_abaixo_limite)} classe(s) "
        f"com {min_observado} segmentos ({', '.join(classes_abaixo_limite)}), "
        f"confirmando max |C_j| = {max_observado} >= {limite_inferior_pcp}."
    )

    # retorna todas as metricas e o texto do PCP em um dicionario
    return {
        "pombos_N": n_pombos,
        "gavetas_m": m,
        "limite_inferior_pcp": limite_inferior_pcp,
        "quociente_euclidiano": quociente_euclidiano,
        "resto_euclidiano": resto_euclidiano,
        "max_observado": max_observado,
        "min_observado": min_observado,
        "desigualdade_confirmada": desigualdade_confirmada,
        "classes_no_limite": classes_no_limite,
        "classes_abaixo_limite": classes_abaixo_limite,
        "qtd_classes_no_limite": len(classes_no_limite),
        "qtd_classes_abaixo_limite": len(classes_abaixo_limite),
        "cardinalidades": cardinalidades,
        "detalhamento_classes": detalhamento_classes,
        "explicacao": explicacao,
    }
