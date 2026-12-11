"""
Aba B1: Trilha Eletiva — Trilha 1 (Algoritmo de Euclides e Teorema Chinês do Resto).
Projeto: CCO Explorer (BCC102 — Matemática Discreta II — UFOP)
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.interface.cache_dados import processar_b1_em_cache
from src.modulo_b.modulo_b_numeros import (
    exportar_resumo_b1_csv,
    exportar_segmentos_b1_csv,
)


def renderizar_aba_b1(pasta_modelos: str = "dados_modelos3D/") -> None:
    """
    Renderiza a Aba B1 do Módulo B (Trilha 1 — Algoritmo de Euclides e TCR):
    - Execução real do Algoritmo de Euclides e Identidade de Bézout para mdc(4, 5);
    - Resolução programática pelo Teorema Chinês do Resto (fórmula construtiva e
      conferência por substituição) obtendo i ≡ 17 (mod 20);
    - Tabela consolidada comparando Nterm128 e Nterm512 (quantidade selecionada,
      coincidência entre os dois métodos, comprimento 3D médio e raio médio) com
      exportação CSV;
    - Inspeção detalhada dos segmentos selecionados por modelo com verificação das
      congruências e exportação CSV;
    - Justificativa da trilha escolhida e discussão crítica (Critério de Pertinência).
    """
    st.subheader("B1 — Trilha 1: Algoritmo de Euclides e Teorema Chinês do Resto")
    st.markdown(
        "Consulta determinística simultânea sobre os identificadores de segmentos "
        "$i \\in \\{0, 1, \\dots, |E| - 1\\}$ nos modelos `Nterm128` e `Nterm512`:"
    )
    st.latex(r"i \equiv 1 \pmod{4} \qquad \text{e} \qquad i \equiv 2 \pmod{5}")

    try:
        resultado_b1 = processar_b1_em_cache(pasta_modelos=pasta_modelos)
    except FileNotFoundError as exc:
        st.warning(
            f"Não foi possível localizar os modelos obrigatórios (`tree3D_Nterm128.vtk` "
            f"e `tree3D_Nterm512.vtk`) em `{pasta_modelos}`. Detalhe: {exc}",
            title="Modelos obrigatórios não encontrados",
        )
        return

    tcr = resultado_b1["tcr"]
    euclides = tcr["euclides"]
    bezout = tcr["bezout"]
    disc = resultado_b1["discussao_b1"]
    tabela_resumo = resultado_b1["tabela_resumo_modelos"]
    consultas_por_modelo = resultado_b1["consultas_por_modelo"]

    m1 = int(tcr["m1"])
    m2 = int(tcr["m2"])
    r1 = int(tcr["r1"])
    r2 = int(tcr["r2"])
    modulo_M = int(tcr["modulo_equivalente"])
    resto_eq = int(tcr["resto_equivalente"])

    # ------------------------------------------------------------------
    # 1 e 2. Algoritmo de Euclides + Teorema Chinês do Resto (calculados)
    # ------------------------------------------------------------------
    col_euclides, col_tcr = st.columns(2)

    with col_euclides:
        with st.container(border=True):
            st.markdown(f"#### 1. Algoritmo de Euclides para $\\operatorname{{mdc}}({m1}, {m2})$")
            df_passos_euclides = pd.DataFrame(
                [
                    {
                        "Passo": p["passo"],
                        "Dividendo": p["dividendo"],
                        "Divisor": p["divisor"],
                        "Quociente": p["quociente"],
                        "Resto": p["resto"],
                        "Divisão Euclidiana": p["equacao"],
                    }
                    for p in euclides["passos"]
                ]
            )
            st.dataframe(
                df_passos_euclides,
                width="stretch",
                hide_index=True,
                alt="Passos calculados do Algoritmo de Euclides para mdc(4, 5)",
            )
            st.markdown(
                f"- **Identidade de Bézout (Euclides Estendido):** `{bezout['identidade_bezout']}`\n"
                f"- **Verificação de Bézout:** `{'OK' if bezout['verificacao_bezout'] else 'Falha'}`"
            )
            st.success(
                f"Calculado pelo Algoritmo de Euclides: $\\operatorname{{mdc}}({m1}, {m2}) = "
                f"{euclides['mdc']}$. Como os módulos são coprimos, existe solução única "
                f"módulo ${m1} \\times {m2} = {modulo_M}$.",
                title="Coprimalidade verificada",
            )

    with col_tcr:
        with st.container(border=True):
            st.markdown("#### 2. Resolução pelo Teorema Chinês do Resto (TCR)")
            st.markdown(
                f"""
- **Módulo combinado:** $M = {m1} \\times {m2} = {modulo_M}$, com $M_1 = {tcr['M1']}$ e $M_2 = {tcr['M2']}$
- **Inverso modular de $M_1$:** $y_1 = {tcr['y1']}$ pois `{tcr['inverso_M1_mod_m1']['expressao']}`
- **Inverso modular de $M_2$:** $y_2 = {tcr['y2']}$ pois `{tcr['inverso_M2_mod_m2']['expressao']}`
- **Combinação construtiva:**
  $$x \\equiv ({r1} \\cdot {tcr['M1']} \\cdot {tcr['y1']}) + ({r2} \\cdot {tcr['M2']} \\cdot {tcr['y2']}) = {tcr['termo_1']} + {tcr['termo_2']} = {tcr['combinacao_bruta']} \\equiv {resto_eq} \\pmod{{{modulo_M}}}$$
- **Conferência por substituição:** $i = {r1} + {m1}k \\Rightarrow {m1}k \\equiv {tcr['diferenca_mod_m2']} \\pmod{{{m2}}} \\Rightarrow k \\equiv {tcr['k_substituicao']} \\pmod{{{m2}}} \\Rightarrow i = {tcr['solucao_substituicao']}$
                """
            )
            st.success(
                f"Classe equivalente obtida: $i \\equiv {resto_eq} \\pmod{{{modulo_M}}}$ "
                f"(IDs `{resto_eq}, {resto_eq + modulo_M}, {resto_eq + 2 * modulo_M}, ...`).",
                title="Solução única do TCR validada",
            )

    st.divider()

    # ------------------------------------------------------------------
    # 3. Resultados Consolidados em Nterm128 e Nterm512 (com médias 3D)
    # ------------------------------------------------------------------
    st.markdown("### 3. Resultados consolidados para `Nterm128` e `Nterm512`")
    st.markdown(
        "Comparação direta entre a seleção pelas **duas congruências simultâneas** "
        f"($i \\equiv {r1} \\pmod{{{m1}}}$ e $i \\equiv {r2} \\pmod{{{m2}}}$) e pela "
        f"**congruência equivalente** ($i \\equiv {resto_eq} \\pmod{{{modulo_M}}}$), "
        "incluindo quantidade selecionada, comprimento 3D médio e raio médio nas unidades originais do VTK."
    )

    col_cards = st.columns(len(tabela_resumo))
    for col_card, item in zip(col_cards, tabela_resumo):
        with col_card:
            with st.container(border=True):
                st.markdown(f"**{item['arquivo']}** (`|E| = {item['total_segmentos_E']}`)")
                c1, c2, c3 = st.columns(3)
                c1.metric(
                    label="Selecionados",
                    value=str(item["selecionados_tcr"]),
                    delta=f"{item['percentual_selecionado']:.2f}% de |E|",
                    delta_color="off",
                    border=True,
                    height="stretch",
                )
                c2.metric(
                    label="Comprimento 3D médio",
                    value=f"{item['comprimento_3d_medio']:.7f}",
                    delta=f"Global: {item['comprimento_3d_medio_global']:.7f}",
                    delta_color="off",
                    border=True,
                    height="stretch",
                )
                c3.metric(
                    label="Raio médio",
                    value=f"{item['raio_medio']:.7f}",
                    delta=f"Global: {item['raio_medio_global']:.7f}",
                    delta_color="off",
                    border=True,
                    height="stretch",
                )

    if resultado_b1["todos_coincidem"]:
        st.success(
            "Nos modelos `Nterm128` e `Nterm512`, a seleção direta pelas duas congruências "
            f"e a seleção por $i \\equiv {resto_eq} \\pmod{{{modulo_M}}}$ retornaram "
            "exatamente os mesmos identificadores e as mesmas médias geométricas.",
            title="Coincidência exata verificada (critério T7)",
        )
    else:
        st.error(
            "Divergência detectada entre a consulta pelas duas congruências e a congruência do TCR.",
            title="Falha na validação cruzada",
        )

    df_resumo = pd.DataFrame(
        [
            {
                "Modelo": item["codigo_modelo"],
                "Arquivo": item["arquivo"],
                "Total |E|": int(item["total_segmentos_E"]),
                "2 congruências": int(item["selecionados_duas_congruencias"]),
                "TCR (mod 20)": int(item["selecionados_tcr"]),
                "Coincidem": "Sim" if item["resultados_coincidem"] else "Não",
                "Comprimento 3D médio": float(item["comprimento_3d_medio"]),
                "Raio médio": float(item["raio_medio"]),
                "Comp. 3D global": float(item["comprimento_3d_medio_global"]),
                "Raio global": float(item["raio_medio_global"]),
                "Primeiros IDs": item["exemplos_str"],
            }
            for item in tabela_resumo
        ]
    )

    st.dataframe(
        df_resumo,
        width="stretch",
        hide_index=True,
        column_config={
            "Comprimento 3D médio": st.column_config.NumberColumn(format="%.7f"),
            "Raio médio": st.column_config.NumberColumn(format="%.7f"),
            "Comp. 3D global": st.column_config.NumberColumn(format="%.7f"),
            "Raio global": st.column_config.NumberColumn(format="%.7f"),
        },
        alt="Resumo comparativo da Trilha 1 em Nterm128 e Nterm512 com médias geométricas",
    )

    df_resumo_csv = pd.DataFrame(
        [
            {
                "arquivo": item["arquivo"],
                "codigo_modelo": item["codigo_modelo"],
                "total_segmentos_E": item["total_segmentos_E"],
                "mdc_m1_m2": item["mdc_m1_m2"],
                "congruencia_equivalente": item["congruencia_equivalente"],
                "selecionados_duas_congruencias": item["selecionados_duas_congruencias"],
                "selecionados_tcr": item["selecionados_tcr"],
                "resultados_coincidem": item["resultados_coincidem"],
                "percentual_selecionado": f"{float(item['percentual_selecionado']):.4f}",
                "comprimento_3d_medio": f"{float(item['comprimento_3d_medio']):.7f}",
                "raio_medio": f"{float(item['raio_medio']):.7f}",
                "comprimento_3d_medio_global": f"{float(item['comprimento_3d_medio_global']):.7f}",
                "raio_medio_global": f"{float(item['raio_medio_global']):.7f}",
                "exemplos_ids": " ".join(str(idx) for idx in item["exemplos_ids"]),
            }
            for item in tabela_resumo
        ]
    )

    col_exp_res1, col_exp_res2 = st.columns(2)
    with col_exp_res1:
        if st.button(
            "Salvar resumo em resultados/b1_trilha1_tcr_resumo.csv",
            icon=":material/save:",
            key="b1_btn_salvar_resumo",
            width="stretch",
        ):
            caminho_salvo = exportar_resumo_b1_csv(
                resultado_b1,
                pasta_saida="resultados",
            )
            st.success(f"Arquivo exportado em `{caminho_salvo.as_posix()}`.")

    with col_exp_res2:
        st.download_button(
            label="Baixar b1_trilha1_tcr_resumo.csv",
            icon=":material/download:",
            data=df_resumo_csv.to_csv(index=False).encode("utf-8"),
            file_name="b1_trilha1_tcr_resumo.csv",
            mime="text/csv",
            key="b1_btn_baixar_resumo",
            width="stretch",
        )

    st.divider()

    # ------------------------------------------------------------------
    # 4. Inspeção Detalhada dos Segmentos Selecionados por Modelo
    # ------------------------------------------------------------------
    st.markdown("### 4. Verificação detalhada dos segmentos selecionados")

    codigos_modelos = list(consultas_por_modelo.keys())
    codigo_selecionado = st.segmented_control(
        "Selecione o modelo para inspecionar os segmentos filtrados:",
        options=codigos_modelos,
        default=codigos_modelos[0],
        required=True,
        format_func=lambda cod: f"{cod} ({consultas_por_modelo[cod]['arquivo']})",
        key="b1_modelo_inspecao",
    )
    if codigo_selecionado is None:
        codigo_selecionado = codigos_modelos[0]

    consulta = consultas_por_modelo[codigo_selecionado]

    st.markdown(
        f"**IDs selecionados em `{consulta['arquivo']}` ({consulta['quantidade_selecionados']} segmentos):**"
    )
    st.code(str(consulta["ids_congruencia_equivalente"]), language="text")

    df_detalhe = pd.DataFrame(
        [
            {
                "ID": item["id"],
                "Origem u": item["u"],
                "Destino v": item["v"],
                f"i mod {m1}": item["i_mod_m1"],
                f"i mod {m2}": item["i_mod_m2"],
                f"i mod {modulo_M}": item["i_mod_M"],
                "Comprimento 3D": float(item["comprimento_3d"]),
                "Raio": float(item["raio"]),
                "2 congruências": "Sim" if item["satisfaz_ambas"] else "Não",
                "TCR": "Sim" if item["satisfaz_tcr"] else "Não",
            }
            for item in consulta["verificacao_segmentos"]
        ]
    )

    st.dataframe(
        df_detalhe,
        width="stretch",
        hide_index=True,
        column_config={
            "Comprimento 3D": st.column_config.NumberColumn(format="%.7f"),
            "Raio": st.column_config.NumberColumn(format="%.7f"),
        },
        alt=f"Segmentos selecionados pela Trilha 1 em {consulta['arquivo']} com verificação modular e atributos 3D",
    )

    nome_csv_seg = f"b1_trilha1_segmentos_{codigo_selecionado}.csv"
    df_seg_csv = pd.DataFrame(
        [
            {
                "id": item["id"],
                "u": item["u"],
                "v": item["v"],
                f"i_mod_{m1}": item["i_mod_m1"],
                f"i_mod_{m2}": item["i_mod_m2"],
                f"i_mod_{modulo_M}": item["i_mod_M"],
                "comprimento_3d": f"{float(item['comprimento_3d']):.7f}",
                "raio": f"{float(item['raio']):.7f}",
                "satisfaz_ambas": item["satisfaz_ambas"],
                "satisfaz_tcr": item["satisfaz_tcr"],
            }
            for item in consulta["verificacao_segmentos"]
        ]
    )

    col_exp_seg1, col_exp_seg2 = st.columns(2)
    with col_exp_seg1:
        if st.button(
            f"Salvar segmentos em resultados/{nome_csv_seg}",
            icon=":material/save:",
            key=f"b1_btn_salvar_seg_{codigo_selecionado}",
            width="stretch",
        ):
            caminho_seg = exportar_segmentos_b1_csv(
                consulta,
                pasta_saida="resultados",
            )
            st.success(f"Arquivo exportado em `{caminho_seg.as_posix()}`.")

    with col_exp_seg2:
        st.download_button(
            label=f"Baixar {nome_csv_seg}",
            icon=":material/download:",
            data=df_seg_csv.to_csv(index=False).encode("utf-8"),
            file_name=nome_csv_seg,
            mime="text/csv",
            key=f"b1_btn_baixar_seg_{codigo_selecionado}",
            width="stretch",
        )

    st.divider()

    # ------------------------------------------------------------------
    # 5. Justificativa da Trilha e Critério de Pertinência (Saída B)
    # ------------------------------------------------------------------
    st.markdown("### 5. Justificativa da trilha e critério de pertinência")
    st.info(
        f"{disc['justificativa_trilha']}\n\n{disc['significado_computacional']}",
        title="Justificativa da escolha da Trilha 1 e utilidade computacional",
    )
    st.warning(
        disc["limitacao_fisiologica"],
        title="Critério de pertinência — limites da classificação dos identificadores",
    )
