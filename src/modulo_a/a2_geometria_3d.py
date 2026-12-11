# Modulo A2 - Geometria Tridimensional (Comprimento Geometrico e Ponto Medio)
# Feito por Bernardo Sant' Anna Costa

from __future__ import annotations

import math
from typing import Any

# A2 - Geometria Tridimensional (Comprimento Geometrico e Ponto Medio)

# Requisito A2 - calcula o comprimento geometrico 3D entre dois pontos P_u e P_v
# formula: l_i = sqrt((x_v - x_u)^2 + (y_v - y_u)^2 + (z_v - z_u)^2)
def calcular_comprimento(
    ponto_u: tuple[float, float, float],
    ponto_v: tuple[float, float, float],
) -> float:
    # separa as coordenadas x, y, z de cada ponto
    xu, yu, zu = ponto_u
    xv, yv, zv = ponto_v

    # calcula a diferenca entre as coordenadas em cada eixo
    dx = xv - xu
    dy = yv - yu
    dz = zv - zu

    # retorna a distancia euclidiana 3D
    return math.sqrt((dx * dx) + (dy * dy) + (dz * dz))


# Requisito A2 - calcula o ponto medio 3D M_i do segmento com extremos P_u e P_v
# formula: M_i = ((x_u + x_v) / 2, (y_u + y_v) / 2, (z_u + z_v) / 2)
def calcular_ponto_medio(
    ponto_u: tuple[float, float, float],
    ponto_v: tuple[float, float, float],
) -> tuple[float, float, float]:
    # separa as coordenadas x, y, z de cada extremo
    xu, yu, zu = ponto_u
    xv, yv, zv = ponto_v

    # calcula a media aritmetica em cada eixo
    mx = (xu + xv) / 2.0
    my = (yu + yv) / 2.0
    mz = (zu + zv) / 2.0

    return (mx, my, mz)


# Requisito A2 - para cada segmento (u, v), incorpora as coordenadas dos extremos P_u e P_v,
# o comprimento 3D (l_i) e o ponto medio M_i = (mx, my, mz)
def incorporar_geometria(
    pontos: list[dict[str, Any]],
    segmentos: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    # cria um dicionario, sendo int o ID do ponto e tuple[float, float, float] as coordenadas (x, y, z)
    arvore: dict[int, tuple[float, float, float]] = {}
    for p in pontos:
        arvore[int(p["id"])] = (
            float(p["x"]),
            float(p["y"]),
            float(p["z"]),
        )

    # incorpora o comprimento e o ponto medio em cada segmento da arvore
    for seg in segmentos:
        u = int(seg["u"])
        v = int(seg["v"])

        # se os pontos extremos existirem na arvore, calcula o comprimento e o ponto medio
        if u in arvore and v in arvore:
            coord_u = arvore[u]
            coord_v = arvore[v]

            comprimento = calcular_comprimento(coord_u, coord_v)
            mx, my, mz = calcular_ponto_medio(coord_u, coord_v)

            seg["coord_u"] = coord_u
            seg["coord_v"] = coord_v
            seg["comprimento_3d"] = comprimento
            seg["ponto_medio"] = (mx, my, mz)
            seg["mx"] = mx
            seg["my"] = my
            seg["mz"] = mz
        else:
            # se algum extremo nao existir na arvore, preenche os campos geometricos com None
            seg["coord_u"] = None
            seg["coord_v"] = None
            seg["comprimento_3d"] = None
            seg["ponto_medio"] = None
            seg["mx"] = None
            seg["my"] = None
            seg["mz"] = None

    return segmentos


# calcula estatisticas descritivas de uma lista de valores numericos
# retorna um dicionario com quantidade, minimo, maximo, media, mediana, desvio padrao e soma
def calcular_estatisticas_descritivas(valores: list[float]) -> dict[str, float]:
    n = len(valores)
    # se a lista estiver vazia retorna tudo zerado
    if n == 0:
        return {
            "quantidade": 0.0,
            "minimo": 0.0,
            "maximo": 0.0,
            "media": 0.0,
            "mediana": 0.0,
            "desvio_padrao": 0.0,
            "soma": 0.0,
        }

    # ordena os valores para encontrar minimo, maximo e mediana
    ordenados = sorted(float(v) for v in valores)
    minimo = ordenados[0]
    maximo = ordenados[-1]

    # soma todos os valores e calcula a media
    soma = 0.0
    for v in ordenados:
        soma += v
    media = soma / n

    # calcula a mediana (valor central se impar, media dos dois centrais se par)
    meio = n // 2
    if n % 2 == 1:
        mediana = ordenados[meio]
    else:
        mediana = (ordenados[meio - 1] + ordenados[meio]) / 2.0

    # calcula o desvio padrao populacional usando a soma dos quadrados das diferencas
    soma_quadrados = 0.0
    for v in ordenados:
        diff = v - media
        soma_quadrados += diff * diff
    desvio_padrao = math.sqrt(soma_quadrados / n)

    # retorna todas as estatisticas em um dicionario
    return {
        "quantidade": float(n),
        "minimo": minimo,
        "maximo": maximo,
        "media": media,
        "mediana": mediana,
        "desvio_padrao": desvio_padrao,
        "soma": soma,
    }
