# Modulo A4 - Identificacao Estrutural dos Pontos e Comparacao com a Tabela 1
# Feito por Bernardo Sant' Anna Costa

from __future__ import annotations

from typing import Any

# tenta importar como pacote relativo; se rodar o arquivo direto, importa local
try:
    from .a1_leitura_vtk import obter_referencia_modelo
except ImportError:
    from a1_leitura_vtk import obter_referencia_modelo

# A4 - identificacao estrutural dos pontos e comparacao com a tabela 1 de referencia do enunciado

# Requisito A4 - usa apenas lacos e contadores simples para calcular o grau de entrada (in_degree)
# e o grau de saida (out_degree) de cada ponto v em V, classificando cada um em:
# - Ponto de entrada: in_degree == 0 e out_degree == 1 (verifica se e o id 0)
# - Bifurcacoes (B): pontos internos com out_degree == 2 e in_degree == 1 (para nao confundir com a entrada)
# - Terminais (T): pontos com out_degree == 0 e in_degree == 1
# - Pontos com graus inesperados, se tiver algum
def identificar_estrutura_pontos(
    pontos: list[dict[str, Any]],
    segmentos: list[dict[str, Any]],
) -> dict[str, Any]:
    in_degree: dict[int, int] = {}
    out_degree: dict[int, int] = {}

    # cria um dicionario, sendo int o ID do ponto e int o grau de entrada e saida
    for p in pontos:
        pid = int(p["id"])
        in_degree[pid] = 0
        out_degree[pid] = 0

    # contagem de conexoes de entrada e saida
    for seg in segmentos:
        u = int(seg["u"])
        v = int(seg["v"])
        if u in out_degree:
            out_degree[u] = out_degree[u] + 1
        if v in in_degree:
            in_degree[v] = in_degree[v] + 1

    pontos_entrada: list[int] = []
    bifurcacoes: list[int] = []
    terminais: list[int] = []
    pontos_grau_inesperado: list[dict[str, int]] = []

    # identifica o tipo de cada ponto com base no grau de entrada e saida
    for p in pontos:
        pid = int(p["id"])
        g_in = in_degree[pid]
        g_out = out_degree[pid]
        g_total = g_in + g_out

        # salva os graus no dicionario do proprio ponto
        p["in_degree"] = g_in
        p["out_degree"] = g_out
        p["grau_total"] = g_total

        if g_in == 0 and g_out == 1:
            pontos_entrada.append(pid)
            p["tipo"] = "Entrada"
        elif g_in == 1 and g_out == 2:
            bifurcacoes.append(pid)
            p["tipo"] = "Bifurcação"
        elif g_in == 1 and g_out == 0:
            terminais.append(pid)
            p["tipo"] = "Terminal"
        else:
            pontos_grau_inesperado.append(
                {
                    "id": pid,
                    "in_degree": g_in,
                    "out_degree": g_out,
                    "grau_total": g_total,
                }
            )
            p["tipo"] = "Inesperado"

    # identifica o ponto de entrada (se tiver apenas um ponto de entrada, e se for o id 0)
    ponto_entrada_id: int | None = (
        pontos_entrada[0] if len(pontos_entrada) == 1 else None
    )
    # se o ponto de entrada for o id 0, confirma que o ponto de entrada e o id 0
    confirmado_id_zero: bool = (
        len(pontos_entrada) == 1 and pontos_entrada[0] == 0
    )

    # retorna o resumo estrutural dos pontos e graus em formato de dicionario
    return {
        "num_pontos_V": len(pontos),
        "num_segmentos_E": len(segmentos),
        "num_terminais_T": len(terminais),
        "num_bifurcacoes_B": len(bifurcacoes),
        "ponto_entrada_id": ponto_entrada_id,
        "pontos_entrada": pontos_entrada,
        "confirmado_id_zero": confirmado_id_zero,
        "bifurcacoes_ids": bifurcacoes,
        "terminais_ids": terminais,
        "pontos_grau_inesperado": pontos_grau_inesperado,
        "in_degree": in_degree,
        "out_degree": out_degree,
    }


# Requisito A4 - compara |V|, |E|, T, B e o ponto de entrada obtidos da estrutura do modelo
# com os valores da tabela 1 de referencia do enunciado
def comparar_com_tabela_referencia(
    nome_arquivo: str,
    estrutura: dict[str, Any],
) -> dict[str, Any]:
    # busca os valores esperados na tabela 1 pelo nome do arquivo
    ref = obter_referencia_modelo(nome_arquivo)

    v_obtido = int(estrutura["num_pontos_V"])
    e_obtido = int(estrutura["num_segmentos_E"])
    t_obtido = int(estrutura["num_terminais_T"])
    b_obtido = int(estrutura["num_bifurcacoes_B"])
    entrada_id = estrutura["ponto_entrada_id"]
    sem_grau_inesperado = len(estrutura["pontos_grau_inesperado"]) == 0

    # se o arquivo nao estiver na tabela 1 (ex: um modelo avulso), retorna sem referencia
    if ref is None:
        return {
            "possui_referencia": False,
            "coincide_tabela_1": False,
            "nterm_esperado": None,
            "V_esperado": None,
            "E_esperado": None,
            "T_esperado": None,
            "B_esperado": None,
            "V_obtido": v_obtido,
            "E_obtido": e_obtido,
            "T_obtido": t_obtido,
            "B_obtido": b_obtido,
            "ponto_entrada_id": entrada_id,
            "diferencas": ["Modelo avulso fora da Tabela 1 de referência."],
        }

    # compara cada valor obtido com o valor esperado e registra qualquer diferenca
    diferencas: list[str] = []
    if v_obtido != ref["V"]:
        diferencas.append(f"|V| obtido ({v_obtido}) != esperado ({ref['V']})")
    if e_obtido != ref["E"]:
        diferencas.append(f"|E| obtido ({e_obtido}) != esperado ({ref['E']})")
    if t_obtido != ref["T"]:
        diferencas.append(f"T obtido ({t_obtido}) != esperado ({ref['T']})")
    if b_obtido != ref["B"]:
        diferencas.append(f"B obtido ({b_obtido}) != esperado ({ref['B']})")
    if entrada_id != 0:
        diferencas.append(f"Ponto de entrada obtido ({entrada_id}) != esperado (0)")
    if not sem_grau_inesperado:
        diferencas.append(
            f"Existem {len(estrutura['pontos_grau_inesperado'])} pontos com graus inesperados"
        )

    # retorna os valores esperados, os obtidos e se bateu exatamente com a tabela 1
    return {
        "possui_referencia": True,
        "coincide_tabela_1": len(diferencas) == 0,
        "nterm_esperado": ref["nterm"],
        "V_esperado": ref["V"],
        "E_esperado": ref["E"],
        "T_esperado": ref["T"],
        "B_esperado": ref["B"],
        "V_obtido": v_obtido,
        "E_obtido": e_obtido,
        "T_obtido": t_obtido,
        "B_obtido": b_obtido,
        "ponto_entrada_id": entrada_id,
        "diferencas": diferencas,
    }
