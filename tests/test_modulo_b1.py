"""
Testes Automatizados com Pytest — Módulo B / Parte B1 — Trilha 1 (CCO Explorer).
Disciplina: BCC102 — Matemática Discreta II (UFOP)

Cobre os requisitos da Parte B1 — Trilha 1 (Algoritmo de Euclides e Teorema
Chinês do Resto), a parcela B1 do teste mínimo de aceitação T7 sobre os modelos
`tree3D_Nterm128.vtk` e `tree3D_Nterm512.vtk`, a exportação CSV e a renderização
das páginas Streamlit correspondentes via `AppTest`.
"""

from __future__ import annotations

import csv
import math
import os
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from src.modulo_a.modulo_a_vtk import resolver_pasta_modelos
from src.modulo_b.modulo_b_numeros import (
    algoritmo_euclides,
    algoritmo_euclides_estendido,
    calcular_inverso_modular,
    consultar_segmentos_trilha1,
    exportar_resumo_b1_csv,
    exportar_segmentos_b1_csv,
    formatar_resumo_b1,
    gerar_discussao_critica_b1,
    processar_parte_b1_modelos,
    resolver_teorema_chines_resto,
)


def obter_diretorio_modelos() -> Path:
    """Obtém o diretório dos modelos VTK de forma configurável (sem caminho absoluto fixo)."""
    caminho_env = os.environ.get(
        "CCO_DADOS_DIR",
        os.environ.get("VTK_DATA_DIR", "dados_modelos3D/"),
    )
    return resolver_pasta_modelos(caminho_env)


@pytest.fixture(scope="module")
def resultado_b1_oficial() -> dict:
    """Executa a Parte B1 (Trilha 1) sobre Nterm128 e Nterm512."""
    pasta = obter_diretorio_modelos()
    return processar_parte_b1_modelos(pasta_modelos=pasta)


# ==============================================================================
# 1. Algoritmo de Euclides, Euclides Estendido e Inverso Modular
# ==============================================================================


def test_algoritmo_euclides_4_e_5() -> None:
    """Verifica mdc(4, 5) = 1 e os passos exatos da Divisão Euclidiana."""
    res = algoritmo_euclides(4, 5)
    assert res["mdc"] == 1
    assert res["coprimos"] is True
    assert len(res["passos"]) == 2
    assert res["passos"][0]["dividendo"] == 5
    assert res["passos"][0]["divisor"] == 4
    assert res["passos"][0]["quociente"] == 1
    assert res["passos"][0]["resto"] == 1
    assert res["passos"][1]["dividendo"] == 4
    assert res["passos"][1]["divisor"] == 1
    assert res["passos"][1]["quociente"] == 4
    assert res["passos"][1]["resto"] == 0


def test_algoritmo_euclides_casos_gerais_e_invalidos() -> None:
    """Verifica Euclides para não-coprimos e rejeição de mdc(0, 0)."""
    res = algoritmo_euclides(18, 12)
    assert res["mdc"] == 6
    assert res["coprimos"] is False

    with pytest.raises(ValueError):
        algoritmo_euclides(0, 0)


def test_euclides_estendido_e_inverso_modular() -> None:
    """Verifica Identidade de Bézout e inversos modulares usados no TCR."""
    bez = algoritmo_euclides_estendido(4, 5)
    assert bez["mdc"] == 1
    assert bez["verificacao_bezout"] is True
    assert 4 * bez["coeficiente_x"] + 5 * bez["coeficiente_y"] == 1

    inv_4_mod_5 = calcular_inverso_modular(4, 5)
    assert inv_4_mod_5["inverso"] == 4
    assert inv_4_mod_5["verificacao"] is True

    inv_5_mod_4 = calcular_inverso_modular(5, 4)
    assert inv_5_mod_4["inverso"] == 1
    assert inv_5_mod_4["verificacao"] is True

    with pytest.raises(ValueError):
        calcular_inverso_modular(2, 4)


# ==============================================================================
# 2. Teorema Chinês do Resto (TCR)
# ==============================================================================


def test_tcr_sistema_oficial_trilha1() -> None:
    """Resolve i ≡ 1 (mod 4) e i ≡ 2 (mod 5) e obtém i ≡ 17 (mod 20)."""
    tcr = resolver_teorema_chines_resto(r1=1, m1=4, r2=2, m2=5)
    assert tcr["euclides"]["mdc"] == 1
    assert tcr["modulo_equivalente"] == 20
    assert tcr["resto_equivalente"] == 17
    assert tcr["solucao_substituicao"] == 17
    assert tcr["metodos_coincidem"] is True
    assert tcr["satisfaz_congruencia_1"] is True
    assert tcr["satisfaz_congruencia_2"] is True
    assert tcr["solucao_valida"] is True
    assert tcr["expressao_equivalente"] == "i ≡ 17 (mod 20)"


def test_tcr_caso_generico_e_modulos_nao_coprimos() -> None:
    """Valida TCR em outro sistema coprimo e erro quando mdc(m1, m2) != 1."""
    tcr = resolver_teorema_chines_resto(r1=2, m1=3, r2=3, m2=5)
    assert tcr["modulo_equivalente"] == 15
    assert tcr["resto_equivalente"] == 8
    assert tcr["solucao_valida"] is True

    with pytest.raises(ValueError):
        resolver_teorema_chines_resto(r1=1, m1=4, r2=2, m2=6)


# ==============================================================================
# 3. Teste de Aceitação T7 (Parte B1): Nterm128 e Nterm512 + Médias Geométricas
# ==============================================================================


@pytest.mark.parametrize(
    ("codigo_modelo", "total_e_esperado", "qtd_esperada", "ultimo_id_esperado"),
    [
        ("Nterm128", 255, 12, 237),
        ("Nterm512", 1023, 51, 1017),
    ],
)
def test_t7_b1_consultas_coincidem_e_medias_geometricas(
    resultado_b1_oficial: dict,
    codigo_modelo: str,
    total_e_esperado: int,
    qtd_esperada: int,
    ultimo_id_esperado: int,
) -> None:
    """
    T7 (Parte B1 — Trilha 1): Valida para Nterm128 e Nterm512 que:
    - A seleção direta pelas duas congruências e pela congruência equivalente
      i ≡ 17 (mod 20) coincidem exatamente;
    - A quantidade selecionada é 12 (Nterm128) e 51 (Nterm512);
    - O comprimento 3D médio e o raio médio conferem exatamente com o cálculo
      direto sobre os segmentos filtrados do VTK.
    """
    assert resultado_b1_oficial["todos_coincidem"] is True
    consulta = resultado_b1_oficial["consultas_por_modelo"][codigo_modelo]

    assert consulta["total_segmentos_E"] == total_e_esperado
    assert consulta["resultados_coincidem"] is True
    assert consulta["quantidade_duas_congruencias"] == qtd_esperada
    assert consulta["quantidade_tcr"] == qtd_esperada
    assert consulta["quantidade_selecionados"] == qtd_esperada

    ids_esperados = list(range(17, total_e_esperado, 20))
    assert ids_esperados[-1] == ultimo_id_esperado
    assert consulta["ids_duas_congruencias"] == ids_esperados
    assert consulta["ids_congruencia_equivalente"] == ids_esperados

    # Verifica cada segmento selecionado individualmente
    segmentos_selecionados = consulta["segmentos_selecionados"]
    assert len(segmentos_selecionados) == qtd_esperada
    for seg in segmentos_selecionados:
        seg_id = int(seg["id"])
        assert seg_id % 4 == 1
        assert seg_id % 5 == 2
        assert seg_id % 20 == 17

    # Confere comprimento médio e raio médio manualmente a partir dos segmentos VTK
    comp_esperado = sum(float(s["comprimento_3d"]) for s in segmentos_selecionados) / qtd_esperada
    raio_esperado = sum(float(s["raio"]) for s in segmentos_selecionados) / qtd_esperada

    assert consulta["comprimento_3d_medio"] > 0.0
    assert consulta["raio_medio"] > 0.0
    assert math.isclose(consulta["comprimento_3d_medio"], comp_esperado, rel_tol=1e-12)
    assert math.isclose(consulta["raio_medio"], raio_esperado, rel_tol=1e-12)
    assert math.isclose(consulta["comprimento_3d_medio_duas"], comp_esperado, rel_tol=1e-12)
    assert math.isclose(consulta["raio_medio_duas"], raio_esperado, rel_tol=1e-12)


def test_b1_discussao_critica_e_resumo_textual(resultado_b1_oficial: dict) -> None:
    """
    Saída obrigatória B e Critério de pertinência: Verifica a justificativa da
    Trilha 1, a limitação fisiológica e o resumo textual completo.
    """
    disc = gerar_discussao_critica_b1()
    assert "Trilha 1" in disc["justificativa_trilha"]
    assert "NÃO se pode concluir" in disc["limitacao_fisiologica"]
    assert "LINES" in disc["limitacao_fisiologica"]

    resumo = formatar_resumo_b1(resultado_b1_oficial)
    assert "mdc(4, 5) = 1" in resumo
    assert "i ≡ 17 (mod 20)" in resumo
    assert "Nterm128" in resumo
    assert "Nterm512" in resumo
    assert "CRITÉRIO DE PERTINÊNCIA" in resumo


# ==============================================================================
# 4. Exportação CSV da Parte B1
# ==============================================================================


def test_exportacao_csvs_b1(resultado_b1_oficial: dict, tmp_path: Path) -> None:
    """Verifica a exportação do resumo consolidado e dos segmentos selecionados em CSV."""
    caminho_resumo = exportar_resumo_b1_csv(resultado_b1_oficial, pasta_saida=tmp_path)
    assert caminho_resumo.exists()
    assert caminho_resumo.name == "b1_trilha1_tcr_resumo.csv"

    with caminho_resumo.open("r", encoding="utf-8") as f_csv:
        leitor = csv.DictReader(f_csv)
        assert leitor.fieldnames == [
            "arquivo",
            "codigo_modelo",
            "total_segmentos_E",
            "mdc_m1_m2",
            "congruencia_equivalente",
            "selecionados_duas_congruencias",
            "selecionados_tcr",
            "resultados_coincidem",
            "percentual_selecionado",
            "comprimento_3d_medio",
            "raio_medio",
            "comprimento_3d_medio_global",
            "raio_medio_global",
            "exemplos_ids",
        ]
        linhas = list(leitor)
        assert len(linhas) == 2
        assert {linha["codigo_modelo"] for linha in linhas} == {"Nterm128", "Nterm512"}

    for codigo, qtd_esperada in (("Nterm128", 12), ("Nterm512", 51)):
        consulta = resultado_b1_oficial["consultas_por_modelo"][codigo]
        caminho_seg = exportar_segmentos_b1_csv(consulta, pasta_saida=tmp_path)
        assert caminho_seg.exists()
        assert caminho_seg.name == f"b1_trilha1_segmentos_{codigo}.csv"

        with caminho_seg.open("r", encoding="utf-8") as f_seg:
            leitor_seg = csv.DictReader(f_seg)
            linhas_seg = list(leitor_seg)
            assert len(linhas_seg) == qtd_esperada
            assert all(linha["i_mod_4"] == "1" for linha in linhas_seg)
            assert all(linha["i_mod_5"] == "2" for linha in linhas_seg)
            assert all(linha["i_mod_20"] == "17" for linha in linhas_seg)


def test_consultar_segmentos_trilha1_lista_sintetica() -> None:
    """Verifica comportamento com lista sintética de segmentos."""
    segmentos = [
        {"id": i, "u": i, "v": i + 1, "comprimento_3d": float(i + 1), "raio": 0.5}
        for i in range(40)
    ]
    res = consultar_segmentos_trilha1(segmentos, nome_arquivo="sintetico.vtk")
    assert res["ids_duas_congruencias"] == [17, 37]
    assert res["ids_congruencia_equivalente"] == [17, 37]
    assert res["resultados_coincidem"] is True
    assert math.isclose(res["comprimento_3d_medio"], (18.0 + 38.0) / 2.0)
    assert math.isclose(res["raio_medio"], 0.5)


# ==============================================================================
# 5. Verificação da Interface Streamlit via AppTest (Módulo B e Módulo E)
# ==============================================================================


def test_interface_streamlit_modulos_b_e_sem_excecoes() -> None:
    """Garante que as páginas do Módulo B (com aba B1) e Módulo E renderizam sem erros."""
    raiz = Path(__file__).resolve().parents[1]
    at = AppTest.from_file(str(raiz / "app.py"), default_timeout=20).run()
    assert not at.exception

    at.switch_page("src/interface/modulo_b/pagina_modulo_b.py").run()
    assert not at.exception
    textos_sucesso_b = [s.value for s in at.success]
    assert any("17" in t and "20" in t for t in textos_sucesso_b)

    at.switch_page("src/interface/modulo_e/pagina_modulo_e.py").run()
    assert not at.exception
    textos_md_e = "\n".join(m.value for m in at.markdown)
    assert "T7 (Módulo B — Partes B0 e B1, Trilha 1)" in textos_md_e
    assert "T8" not in textos_md_e
