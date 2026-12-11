# Modulo B0.1 - Agrupamento por Aritmetica Modular e Estatisticas por Classe
# Feito por Bernardo Sant' Anna Costa
#
# Nota sobre o operador % em Python e o Algoritmo da Divisao Euclidiana:
# para qualquer dividendo inteiro a e divisor positivo b > 0, o Algoritmo da
# Divisao Euclidiana garante inteiros unicos q (quociente) e r (resto) com
# a = b * q + r e 0 <= r < b.
# Em Python, o operador % retorna exatamente esse resto nao-negativo entre 0 e b - 1.
# Assim, para m = 7, cada segmento i tem um unico resto j = i % 7 em {0, 1, 2, 3, 4, 5, 6},
# garantindo que as classes de congruencia formam uma particao bem definida de E.

from __future__ import annotations

from typing import Any

# B0.1 - Agrupamento por Aritmetica Modular e Estatisticas por Classe


# calcula o comprimento 3D medio e o raio medio dos segmentos de uma classe C_j
# usa apenas lacos simples e mantem as unidades originais do arquivo VTK
def calcular_medias_geometricas_classe(
    segmentos_classe: list[dict[str, Any]],
) -> dict[str, float]:
    qtd = len(segmentos_classe)
    # se a classe estiver vazia retorna somas e medias zeradas
    if qtd == 0:
        return {
            "comprimento_3d_soma": 0.0,
            "comprimento_3d_medio": 0.0,
            "raio_soma": 0.0,
            "raio_medio": 0.0,
        }

    soma_comprimento = 0.0
    cont_comprimento = 0
    soma_raio = 0.0
    cont_raio = 0

    # soma o comprimento e o raio de todos os segmentos validos da classe
    for seg in segmentos_classe:
        comp = seg.get("comprimento_3d")
        if comp is not None:
            soma_comprimento += float(comp)
            cont_comprimento += 1

        raio = seg.get("raio")
        if raio is not None:
            soma_raio += float(raio)
            cont_raio += 1

    # evita divisao por zero caso algum atributo esteja ausente
    media_comprimento = (
        soma_comprimento / cont_comprimento if cont_comprimento > 0 else 0.0
    )
    media_raio = soma_raio / cont_raio if cont_raio > 0 else 0.0

    # retorna as somas e medias em um dicionario
    return {
        "comprimento_3d_soma": soma_comprimento,
        "comprimento_3d_medio": media_comprimento,
        "raio_soma": soma_raio,
        "raio_medio": media_raio,
    }


# Requisito B0.1 - distribui os segmentos (na ordem da secao LINES) em m classes de residuos modulo m:
# C_j = {i : i ≡ j (mod m)}, para j = 0, 1, ..., m - 1 (padrao m = 7)
# usa j = i % m seguindo a Divisao Euclidiana e retorna dicionario com as classes e a tabela de estatisticas
def agrupar_segmentos_por_modulo(
    segmentos: list[dict[str, Any]],
    m: int = 7,
    qtd_exemplos: int = 5,
) -> dict[str, Any]:
    # valida se o modulo informado e positivo
    if m <= 0:
        raise ValueError(f"O módulo m deve ser um inteiro positivo (recebido: {m}).")

    # cria as m gavetas vazias para os restos 0, 1, ..., m - 1
    classes_segmentos: dict[int, list[dict[str, Any]]] = {}
    classes_ids: dict[int, list[int]] = {}
    for j in range(m):
        classes_segmentos[j] = []
        classes_ids[j] = []

    # distribui cada segmento na gaveta correspondente ao resto da divisao do seu id por m
    for indice_ordem, seg in enumerate(segmentos):
        seg_id = int(seg.get("id", indice_ordem))
        # pela Divisao Euclidiana (i = m*q + j, 0 <= j < m), % em Python da um unico resto j em {0..m-1}
        resto_j = seg_id % m
        classes_segmentos[resto_j].append(seg)
        classes_ids[resto_j].append(seg_id)

    classes_conjuntos: dict[int, set[int]] = {}
    tabela_classes: list[dict[str, Any]] = []
    total_segmentos = len(segmentos)

    # monta os conjuntos de IDs e a tabela com contagem, proporcao, medias e exemplos de cada classe
    for j in range(m):
        segs_j = classes_segmentos[j]
        ids_j = classes_ids[j]
        classes_conjuntos[j] = set(ids_j)

        medias = calcular_medias_geometricas_classe(segs_j)
        qtd_j = len(ids_j)
        proporcao = (qtd_j / total_segmentos) if total_segmentos > 0 else 0.0
        exemplos = ids_j[:qtd_exemplos]

        tabela_classes.append(
            {
                "classe": f"C_{j}",
                "resto_j": j,
                "modulo_m": m,
                "congruencia": f"i ≡ {j} (mod {m})",
                "quantidade": qtd_j,
                "proporcao": proporcao,
                "percentual": proporcao * 100.0,
                "comprimento_3d_medio": medias["comprimento_3d_medio"],
                "raio_medio": medias["raio_medio"],
                "comprimento_3d_soma": medias["comprimento_3d_soma"],
                "raio_soma": medias["raio_soma"],
                "exemplos_ids": exemplos,
                "exemplos_str": ", ".join(str(idx) for idx in exemplos),
                "ids_segmentos": list(ids_j),
            }
        )

    # retorna o dicionario completo do agrupamento modular
    return {
        "modulo_m": m,
        "total_segmentos": total_segmentos,
        "classes_segmentos": classes_segmentos,
        "classes_ids": classes_ids,
        "classes_conjuntos": classes_conjuntos,
        "tabela_classes": tabela_classes,
    }
