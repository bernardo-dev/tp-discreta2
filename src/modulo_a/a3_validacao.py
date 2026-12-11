# Modulo A3 - Validacao da Representacao e Consistencia dos Dados VTK
# Feito por Bernardo Sant' Anna Costa

from __future__ import annotations

import math
from typing import Any

# A3 - Validacao da Representacao e Consistencia dos Dados


# Requisito A3 - verifica a consistencia estrutural e numerica do arquivo VTK:
# 1. se os totais de pontos e segmentos lidos batem com os declarados no cabecalho
# 2. se todos os identificadores u e v citados em LINES existem em POINTS
# 3. se existe exatamente um valor de raio valido para cada segmento lido
# retorna um dicionario com valido (bool) e a lista de inconsistencias encontradas
def validar_dados_vtk(dados_vtk: dict[str, Any]) -> dict[str, Any]:
    # extrai cabecalho, pontos, segmentos e raios do dicionario lido em A1
    cabecalho = dados_vtk.get("cabecalho", {})
    pontos: list[dict[str, Any]] = dados_vtk.get("pontos", [])
    segmentos: list[dict[str, Any]] = dados_vtk.get("segmentos", [])
    raios: list[float] = dados_vtk.get("raios", [])

    inconsistencias: list[str] = []

    # guarda quantos itens realmente foram lidos no arquivo
    num_pontos_lidos = len(pontos)
    num_segmentos_lidos = len(segmentos)
    num_raios_lidos = len(raios)

    # pega os totais que foram declarados no cabecalho do VTK
    num_pontos_decl = cabecalho.get("num_pontos_declarado")
    num_linhas_decl = cabecalho.get("num_linhas_declarado")
    num_cell_data_decl = cabecalho.get("num_cell_data_declarado")
    sobra_floats = cabecalho.get("sobra_floats_pontos", 0)
    linhas_malformadas = cabecalho.get("linhas_malformadas", [])

    # 1. verificacao dos totais declarados no cabecalho VTK (POINTS e LINES)
    contagem_pontos_ok = (
        num_pontos_decl is not None
        and num_pontos_lidos == num_pontos_decl
        and num_pontos_lidos > 0
        and sobra_floats == 0
    )
    if num_pontos_decl is None:
        inconsistencias.append("Cabeçalho POINTS ausente no arquivo VTK.")
    elif num_pontos_lidos != num_pontos_decl:
        inconsistencias.append(
            f"Quantidade de pontos lidos ({num_pontos_lidos}) difere do total "
            f"declarado em POINTS ({num_pontos_decl})."
        )
    if sobra_floats != 0:
        inconsistencias.append(
            f"Coordenadas incompletas em POINTS: sobraram {sobra_floats} valores float."
        )

    # verifica se a quantidade de segmentos bate com o cabecalho LINES e se nao houve linha malformada
    contagem_segmentos_ok = (
        num_linhas_decl is not None
        and num_segmentos_lidos == num_linhas_decl
        and num_segmentos_lidos > 0
        and len(linhas_malformadas) == 0
    )
    if num_linhas_decl is None:
        inconsistencias.append("Cabeçalho LINES ausente no arquivo VTK.")
    elif num_segmentos_lidos != num_linhas_decl:
        inconsistencias.append(
            f"Quantidade de segmentos lidos ({num_segmentos_lidos}) difere do "
            f"total declarado em LINES ({num_linhas_decl})."
        )
    if linhas_malformadas:
        inconsistencias.append(
            f"Encontradas {len(linhas_malformadas)} linhas malformadas na seção LINES."
        )

    # 2. verificacao de existencia dos identificadores u e v em POINTS
    ids_pontos_validos: set[int] = {int(p["id"]) for p in pontos}
    extremos_inexistentes: list[tuple[int, int, int]] = []
    registros_nao_binarios: list[int] = []
    auto_lacos: list[int] = []

    # percorre cada segmento conferindo se o formato e '2 u v', se u e v existem e se u != v
    for seg in segmentos:
        seg_id = int(seg["id"])
        u = int(seg["u"])
        v = int(seg["v"])
        qtd_vert = int(seg.get("qtd_vertices_registro", 2))

        if qtd_vert != 2:
            registros_nao_binarios.append(seg_id)
        if u not in ids_pontos_validos or v not in ids_pontos_validos:
            extremos_inexistentes.append((seg_id, u, v))
        if u == v:
            auto_lacos.append(seg_id)

    extremos_validos = (
        len(extremos_inexistentes) == 0
        and len(registros_nao_binarios) == 0
        and len(auto_lacos) == 0
    )
    if extremos_inexistentes:
        amostra = extremos_inexistentes[:5]
        inconsistencias.append(
            f"Identificadores em LINES fora do conjunto POINTS (ex.: {amostra})."
        )
    if registros_nao_binarios:
        inconsistencias.append(
            f"Registros em LINES com formato diferente de '2 u v' nos segmentos: "
            f"{registros_nao_binarios[:5]}."
        )
    if auto_lacos:
        inconsistencias.append(
            f"Segmentos degenerados com extremo inicial igual ao final (u == v): "
            f"{auto_lacos[:5]}."
        )

    # 3. verificacao se existe apenas um valor de raio por segmento e se todos sao positivos
    raios_invalidos: list[int] = []
    for seg in segmentos:
        r = seg.get("raio")
        if r is None or math.isnan(float(r)) or float(r) <= 0.0:
            raios_invalidos.append(int(seg["id"]))

    raios_completos = (
        num_raios_lidos == num_segmentos_lidos
        and (num_cell_data_decl is None or num_cell_data_decl == num_segmentos_lidos)
        and len(raios_invalidos) == 0
    )
    if num_raios_lidos != num_segmentos_lidos:
        inconsistencias.append(
            f"Quantidade de raios lidos ({num_raios_lidos}) difere da quantidade "
            f"de segmentos ({num_segmentos_lidos})."
        )
    if num_cell_data_decl is not None and num_cell_data_decl != num_segmentos_lidos:
        inconsistencias.append(
            f"Total declarado em CELL_DATA ({num_cell_data_decl}) difere do total "
            f"de segmentos ({num_segmentos_lidos})."
        )
    if raios_invalidos:
        inconsistencias.append(
            f"Segmentos com valor de raio ausente ou não positivo: {raios_invalidos[:5]}."
        )

    # so considera o arquivo valido se nao houve nenhuma inconsistencia
    valido = len(inconsistencias) == 0
    mensagens = (
        [
            f"OK: {num_pontos_lidos} pontos validados, {num_segmentos_lidos} "
            f"segmentos orientados e {num_raios_lidos} raios consistentes."
        ]
        if valido
        else list(inconsistencias)
    )

    # retorna o relatorio completo da validacao em formato de dicionario
    return {
        "valido": valido,
        "status": "OK" if valido else "INCONSISTENTE",
        "inconsistencias": inconsistencias,
        "mensagens": mensagens,
        "contagem_pontos_ok": contagem_pontos_ok,
        "contagem_segmentos_ok": contagem_segmentos_ok,
        "extremos_validos": extremos_validos,
        "raios_completos": raios_completos,
        "num_pontos_lidos": num_pontos_lidos,
        "num_pontos_declarado": num_pontos_decl,
        "num_segmentos_lidos": num_segmentos_lidos,
        "num_linhas_declarado": num_linhas_decl,
        "num_raios_lidos": num_raios_lidos,
        "num_cell_data_declarado": num_cell_data_decl,
    }
