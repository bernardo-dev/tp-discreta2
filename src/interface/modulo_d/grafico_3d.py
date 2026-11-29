"""
Renderizador 3D de Relações e Ancestralidade — Módulo D.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import plotly.graph_objects as go

from src.modulo_d.d5_d6_fechos_ordem import (
    consultar_ancestralidade,
)


def construir_figura_3d_ancestralidade(
    modelo_a,
    resultado_d5,
    ponto_id,
    espessura_proporcional=True,
    fator_espessura=1.0,
    mostrar_ids=True,
    mostrar_incomparaveis=True,
):

    consulta = consultar_ancestralidade(
        ponto_id,
        resultado_d5["fecho_transitivo"],
        resultado_d5["vertices"],
    )

    ancestrais = set(consulta["ancestrais"])
    descendentes = set(consulta["descendentes"])
    incomparaveis = set(consulta["incomparaveis"])

    segmentos = modelo_a["segmentos"]

    cores = {
        "Ancestrais": "#00D9FF",
        "Descendentes": "#FFA500",
        "Ponto selecionado": "#C000FF",
        "Incomparáveis": "#64748B",
        "Demais segmentos": "#64748B",
    }

    coordenadas = {}

    for seg in segmentos:
        coordenadas[seg["u"]] = seg["coord_u"]
        coordenadas[seg["v"]] = seg["coord_v"]

    figura = go.Figure()

    raio_maximo = max(
        (seg["raio"] for seg in segmentos),
        default=1.0,
    ) or 1.0

    legendas = set()

    # Segmentos vasculares reais.

    for seg in segmentos:

        u = seg["u"]
        v = seg["v"]

        if (
            u in ancestrais
            and (v in ancestrais or v == ponto_id)
        ):
            categoria = "Ancestrais"

        elif (
            v in descendentes
            and (u in descendentes or u == ponto_id)
        ):
            categoria = "Descendentes"

        else:
            categoria = "Demais segmentos"

        if (
            categoria == "Demais segmentos"
            and not mostrar_incomparaveis
        ):
            continue

        if espessura_proporcional:
            largura = (
                1.5 + 6 * seg["raio"] / raio_maximo
            ) * fator_espessura
        else:
            largura = 3 * fator_espessura

        a = seg["coord_u"]
        b = seg["coord_v"]

        figura.add_trace(
            go.Scatter3d(
                x=[a[0], b[0]],
                y=[a[1], b[1]],
                z=[a[2], b[2]],
                mode="lines",
                name=categoria,
                legendgroup=categoria,
                showlegend=categoria not in legendas,
                line=dict(
                    color=cores[categoria],
                    width=largura,
                ),
                opacity=(
                    0.25
                    if categoria == "Demais segmentos"
                    else 1.0
                ),
                hovertemplate=(
                    f"Segmento: {seg['id']}<br>"
                    f"Relação: ({u}, {v})<br>"
                    f"Raio: {seg['raio']:.7f}<br>"
                    f"Categoria: {categoria}"
                    "<extra></extra>"
                ),
            )
        )

        legendas.add(categoria)

    # Classificação dos pontos.

    grupos = {
        "Ancestrais": ancestrais,
        "Descendentes": descendentes,
        "Incomparáveis": incomparaveis,
        "Ponto selecionado": {ponto_id},
    }

    for categoria, ids in grupos.items():

        if not ids:
            continue

        if (
            categoria == "Incomparáveis"
            and not mostrar_incomparaveis
        ):
            continue

        ids = sorted(ids)

        figura.add_trace(
            go.Scatter3d(
                x=[coordenadas[i][0] for i in ids],
                y=[coordenadas[i][1] for i in ids],
                z=[coordenadas[i][2] for i in ids],
                mode=(
                    "markers+text"
                    if mostrar_ids
                    else "markers"
                ),
                text=[str(i) for i in ids],
                textposition="top center",
                name=categoria,
                legendgroup=categoria,
                showlegend=categoria not in legendas,
                marker=dict(
                    size=(
                        9
                        if categoria == "Ponto selecionado"
                        else 5
                    ),
                    color=cores[categoria],
                    symbol=(
                        "diamond"
                        if categoria == "Ponto selecionado"
                        else "circle"
                    ),
                ),
                hovertemplate=(
                    "Ponto: %{text}<br>"
                    f"Categoria: {categoria}"
                    "<extra></extra>"
                ),
            )
        )

        legendas.add(categoria)

    figura.update_layout(
        template="plotly_dark",
        height=700,
        margin=dict(l=0, r=0, t=30, b=0),
        legend=dict(
            orientation="h",
            y=1.02,
            x=0,
        ),
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="data",
        ),
        uirevision="modulo_d",
    )

    return figura