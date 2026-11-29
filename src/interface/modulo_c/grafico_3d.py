"""
Construção do Gráfico Interativo 3D (Plotly) — Módulo C.
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

from typing import Any

import plotly.graph_objects as go


# Paleta de cores dos conjuntos geométricos
PALETA_CONJUNTOS = {
    "Somente A": "#00E5FF",
    "Somente B": "#FF9100",
    "Interseção A ∩ B": "#AA00FF",
    "Fora da união": "#64748B",
}


def identificar_categoria(
    id_segmento: int,
    A: set[int],
    B: set[int],
) -> str:
    """Identifica a categoria geométrica de um segmento."""

    if id_segmento in A and id_segmento in B:
        return "Interseção A ∩ B"

    if id_segmento in A:
        return "Somente A"

    if id_segmento in B:
        return "Somente B"

    return "Fora da união"


def construir_figura_3d_inclusao_exclusao(
    modelo_a: dict[str, Any],
    resultado_c14: dict[str, Any],
    conjunto_destaque: str = "Todos os conjuntos",
    espessura_proporcional: bool = True,
    fator_espessura: float = 1.0,
    mostrar_pontos_medios: bool = True,
    mostrar_entrada: bool = True,
) -> go.Figure:
    """
    Constrói a árvore vascular interativa do Módulo C,
    destacando os conjuntos do princípio da
    inclusão-exclusão geométrica (C1.4).
    """

    segmentos = modelo_a["segmentos"]
    pontos = modelo_a["pontos"]

    fig = go.Figure()

    if not segmentos or not pontos:
        return fig

    A = resultado_c14["conjunto_A"]
    B = resultado_c14["conjunto_B"]

    universo = {
        segmento["id"]
        for segmento in segmentos
    }

    conjuntos = {
        "Todos os conjuntos": universo,
        "Conjunto A": A,
        "Conjunto B": B,
        "Somente A": A - B,
        "Somente B": B - A,
        "Interseção A ∩ B": A & B,
        "União A ∪ B": A | B,
        "Fora da união": universo - (A | B),
    }

    ids_destaque = conjuntos[conjunto_destaque]

    raio_maximo = max(
        float(seg["raio"])
        for seg in segmentos
    )

    categorias_exibidas = set()

    # ==========================================================
    # Segmentos vasculares
    # ==========================================================

    for seg in segmentos:

        i = seg["id"]

        categoria = identificar_categoria(i, A, B)

        destacado = i in ids_destaque

        cor = (
            PALETA_CONJUNTOS[categoria]
            if destacado
            else "#475569"
        )

        opacidade = 1.0 if destacado else 0.15

        if espessura_proporcional and raio_maximo > 0:

            largura = (
                2.0
                + 6.0 * float(seg["raio"]) / raio_maximo
            ) * fator_espessura

        else:
            largura = 3.0 * fator_espessura

        xu, yu, zu = seg["coord_u"]
        xv, yv, zv = seg["coord_v"]

        texto_hover = (
            f"Segmento: {i}<br>"
            f"Origem: {seg['u']}<br>"
            f"Destino: {seg['v']}<br>"
            f"Raio: {seg['raio']:.7f}<br>"
            f"Comprimento 3D: "
            f"{seg['comprimento_3d']:.7f}<br>"
            f"Categoria: {categoria}"
        )

        nome_legenda = (
            categoria
            if destacado
            else "Demais segmentos"
        )

        mostrar_legenda = (
            nome_legenda not in categorias_exibidas
        )

        fig.add_trace(
            go.Scatter3d(
                x=[xu, xv],
                y=[yu, yv],
                z=[zu, zv],
                mode="lines",
                line=dict(
                    color=cor,
                    width=largura,
                ),
                opacity=opacidade,
                name=nome_legenda,
                legendgroup=nome_legenda,
                showlegend=mostrar_legenda,
                text=[texto_hover, texto_hover],
                hovertemplate=(
                    "%{text}<extra></extra>"
                ),
            )
        )

        categorias_exibidas.add(nome_legenda)

    # ==========================================================
    # Pontos médios dos segmentos destacados
    # ==========================================================

    if mostrar_pontos_medios:

        segmentos_destaque = [
            seg
            for seg in segmentos
            if seg["id"] in ids_destaque
        ]

        fig.add_trace(
            go.Scatter3d(
                x=[
                    seg["mx"]
                    for seg in segmentos_destaque
                ],
                y=[
                    seg["my"]
                    for seg in segmentos_destaque
                ],
                z=[
                    seg["mz"]
                    for seg in segmentos_destaque
                ],
                mode="markers",
                marker=dict(
                    size=3,
                    symbol="diamond",
                    color=[
                        PALETA_CONJUNTOS[
                            identificar_categoria(
                                seg["id"], A, B
                            )
                        ]
                        for seg in segmentos_destaque
                    ],
                ),
                name="Pontos médios",
                text=[
                    f"Ponto médio do segmento {seg['id']}"
                    for seg in segmentos_destaque
                ],
                hovertemplate=(
                    "%{text}<extra></extra>"
                ),
            )
        )

    # ==========================================================
    # Ponto de entrada
    # ==========================================================

    if mostrar_entrada:

        entrada_id = modelo_a["estrutura"][
            "ponto_entrada_id"
        ]

        entrada = next(
            (
                seg
                for seg in segmentos
                if seg["u"] == entrada_id
            ),
            None,
        )

        if entrada is not None:

            x, y, z = entrada["coord_u"]

            fig.add_trace(
                go.Scatter3d(
                    x=[x],
                    y=[y],
                    z=[z],
                    mode="markers",
                    marker=dict(
                        size=8,
                        color="#00E676",
                        symbol="diamond",
                    ),
                    name=f"Ponto de entrada (ID {entrada_id})",
                    hovertemplate=(
                        f"Entrada: ID {entrada_id}"
                        "<extra></extra>"
                    ),
                )
            )

    # ==========================================================
    # Configuração visual
    # ==========================================================

    fig.update_layout(
        template="plotly_dark",
        height=700,
        margin=dict(
            l=0,
            r=0,
            t=30,
            b=0,
        ),
        scene=dict(
            xaxis_title="X (unidades originais VTK)",
            yaxis_title="Y (unidades originais VTK)",
            zaxis_title="Z (unidades originais VTK)",
            aspectmode="data",
            camera=dict(
                eye=dict(
                    x=1.5,
                    y=1.5,
                    z=1.2,
                )
            ),
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
        ),
        uirevision="modulo_c_3d",
    )

    return fig