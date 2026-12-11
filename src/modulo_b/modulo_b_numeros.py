# Modulo B - Teoria dos Numeros Aplicada a Consulta dos Segmentos (Partes B0 e B1)
# Feito por Bernardo Sant' Anna Costa
# integra a Parte B0 (classes mod 7, particao, PCP e consultas) e a Parte B1 (Euclides e TCR)
# com os dados geometricos vindos do Modulo A, sem dependencias de interface grafica

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Any

# tenta importar funcoes do Modulo A; se rodar este arquivo direto, adiciona a raiz do projeto ao sys.path
try:
    from src.modulo_a.modulo_a_vtk import (
        processar_modelo_vtk,
        resolver_pasta_modelos,
        transformar_nome_do_arquivo,
    )
except ImportError:
    import sys

    RAIZ_PROJETO = Path(__file__).resolve().parents[2]
    if str(RAIZ_PROJETO) not in sys.path:
        sys.path.insert(0, str(RAIZ_PROJETO))
    from src.modulo_a.modulo_a_vtk import (
        processar_modelo_vtk,
        resolver_pasta_modelos,
        transformar_nome_do_arquivo,
    )

# tenta importar os submodulos do Modulo B via pacote relativo; se rodar direto, importa local
try:
    from .b0_1_agrupamento_modular import (
        agrupar_segmentos_por_modulo,
        calcular_medias_geometricas_classe,
    )
    from .b0_2_validacao_particao import validar_particao_modular
    from .b0_3_casa_dos_pombos import analisar_principio_casa_dos_pombos
    from .b0_4_consulta_residuos import (
        consultar_por_residuo,
        gerar_discussao_critica_b04,
    )
    from .b1_trilha1_tcr import (
        MODELOS_OBRIGATORIOS_B1,
        algoritmo_euclides,
        algoritmo_euclides_estendido,
        calcular_inverso_modular,
        consultar_segmentos_trilha1,
        gerar_discussao_critica_b1,
        processar_parte_b1_modelos,
        resolver_teorema_chines_resto,
    )
except ImportError:
    from b0_1_agrupamento_modular import (
        agrupar_segmentos_por_modulo,
        calcular_medias_geometricas_classe,
    )
    from b0_2_validacao_particao import validar_particao_modular
    from b0_3_casa_dos_pombos import analisar_principio_casa_dos_pombos
    from b0_4_consulta_residuos import (
        consultar_por_residuo,
        gerar_discussao_critica_b04,
    )
    from b1_trilha1_tcr import (
        MODELOS_OBRIGATORIOS_B1,
        algoritmo_euclides,
        algoritmo_euclides_estendido,
        calcular_inverso_modular,
        consultar_segmentos_trilha1,
        gerar_discussao_critica_b1,
        processar_parte_b1_modelos,
        resolver_teorema_chines_resto,
    )


# Pipeline completo da Parte B0 (B0.1 + B0.2 + B0.3 + B0.4)

# executa em sequencia B0.1 (agrupamento modular), B0.2 (validacao da particao),
# B0.3 (Casa dos Pombos) e B0.4 (consultas por residuo e discussao critica) sobre os segmentos do Modulo A
def processar_parte_b0_segmentos(
    segmentos: list[dict[str, Any]],
    m: int = 7,
    nome_arquivo: str = "tree3D_Nterm128.vtk",
    codigo_modelo: str | None = None,
) -> dict[str, Any]:
    codigo = (
        codigo_modelo
        if codigo_modelo is not None
        else transformar_nome_do_arquivo(nome_arquivo)
    )

    # etapas B0.1, B0.2 e B0.3
    agrupamento = agrupar_segmentos_por_modulo(segmentos, m=m)
    validacao_particao = validar_particao_modular(
        agrupamento,
        total_segmentos_esperado=len(segmentos),
    )
    casa_dos_pombos = analisar_principio_casa_dos_pombos(agrupamento)

    # etapa B0.4: pre-calcula a consulta deterministica para cada resto j de 0 ate m - 1
    consultas_por_residuo: dict[int, dict[str, Any]] = {}
    for j in range(m):
        consultas_por_residuo[j] = consultar_por_residuo(
            segmentos=segmentos,
            resto_j=j,
            m=m,
        )

    # gera os textos de discussao critica da Parte B0.4
    discussao_b04 = gerar_discussao_critica_b04(
        nome_arquivo=nome_arquivo,
        total_segmentos=len(segmentos),
        m=m,
    )

    # retorna um dicionario completo com todos os resultados da Parte B0
    return {
        "arquivo": Path(nome_arquivo).name,
        "codigo_modelo": codigo,
        "modulo_m": m,
        "total_segmentos_E": len(segmentos),
        "agrupamento": agrupamento,
        "tabela_classes": agrupamento["tabela_classes"],
        "validacao_particao": validacao_particao,
        "casa_dos_pombos": casa_dos_pombos,
        "consultas_por_residuo": consultas_por_residuo,
        "discussao_b04": discussao_b04,
    }


# executa a Parte B0 direto a partir de um modelo ja carregado pelo Modulo A
# ou a partir do nome/caminho de um arquivo .vtk (padrao: tree3D_Nterm128.vtk)
def processar_parte_b0_modelo(
    modelo_ou_arquivo: dict[str, Any] | str | Path = "tree3D_Nterm128.vtk",
    pasta_modelos: str | Path = "dados_modelos3D/",
    m: int = 7,
) -> dict[str, Any]:
    # se ja recebeu o dicionario processado do Modulo A, reutiliza direto; senao le do disco
    if isinstance(modelo_ou_arquivo, dict):
        modelo_a = modelo_ou_arquivo
    else:
        caminho_informado = Path(modelo_ou_arquivo)
        if caminho_informado.exists() and caminho_informado.is_file():
            caminho_vtk = caminho_informado
        else:
            diretorio = resolver_pasta_modelos(pasta_modelos)
            nome_arq = caminho_informado.name
            if not nome_arq.endswith(".vtk"):
                codigo = transformar_nome_do_arquivo(nome_arq)
                nome_arq = f"tree3D_{codigo}.vtk"
            caminho_vtk = diretorio / nome_arq

        modelo_a = processar_modelo_vtk(caminho_vtk)

    # roda o pipeline da Parte B0 usando os segmentos do modelo e anexa o modelo_a no retorno
    resultado_b0 = processar_parte_b0_segmentos(
        segmentos=modelo_a["segmentos"],
        m=m,
        nome_arquivo=modelo_a["arquivo"],
        codigo_modelo=modelo_a["codigo_modelo"],
    )
    resultado_b0["modelo_a"] = modelo_a
    return resultado_b0


# Exportacao CSV e Resumo Textual da Parte B0

# Requisito B0.1 - exporta a tabela das classes de residuos modulo m em CSV
# padrao para Nterm128 e m = 7: resultados/b0_classes_mod7_Nterm128.csv
def exportar_classes_modulares_csv(
    resultado_ou_tabela: dict[str, Any] | list[dict[str, Any]],
    nome_modelo: str | None = None,
    m: int | None = None,
    caminho_saida: str | Path | None = None,
    pasta_saida: str | Path = "resultados",
) -> Path:
    # aceita tanto o dicionario completo da Parte B0 quanto diretamente a lista da tabela
    if isinstance(resultado_ou_tabela, dict):
        tabela = resultado_ou_tabela["tabela_classes"]
        if nome_modelo is None:
            nome_modelo = resultado_ou_tabela.get("codigo_modelo", "Nterm128")
        if m is None:
            m = int(resultado_ou_tabela.get("modulo_m", 7))
    else:
        tabela = resultado_ou_tabela
        if nome_modelo is None:
            nome_modelo = "Nterm128"
        if m is None:
            m = int(tabela[0]["modulo_m"]) if tabela else 7

    # monta o caminho de destino e garante que a pasta de saida exista
    codigo_limpo = transformar_nome_do_arquivo(str(nome_modelo))

    if caminho_saida is not None:
        destino = Path(caminho_saida)
    else:
        diretorio_saida = Path(pasta_saida)
        destino = diretorio_saida / f"b0_classes_mod{m}_{codigo_limpo}.csv"

    destino.parent.mkdir(parents=True, exist_ok=True)

    colunas = [
        "classe",
        "resto_j",
        "modulo_m",
        "quantidade",
        "comprimento_3d_medio",
        "raio_medio",
        "exemplos_ids",
    ]

    # grava o arquivo CSV com as metricas de cada classe C_0 ... C_{m-1}
    with destino.open("w", newline="", encoding="utf-8") as f_csv:
        escritor = csv.DictWriter(f_csv, fieldnames=colunas)
        escritor.writeheader()
        for item in tabela:
            exemplos = item.get("exemplos_ids", [])
            exemplos_fmt = " ".join(str(idx) for idx in exemplos)
            escritor.writerow(
                {
                    "classe": item["classe"],
                    "resto_j": item["resto_j"],
                    "modulo_m": item["modulo_m"],
                    "quantidade": item["quantidade"],
                    "comprimento_3d_medio": f"{float(item['comprimento_3d_medio']):.7f}",
                    "raio_medio": f"{float(item['raio_medio']):.7f}",
                    "exemplos_ids": exemplos_fmt,
                }
            )

    return destino


# formata um resumo textual completo da Parte B0 (B0.1, B0.2, B0.3 e B0.4) para terminal e interface
def formatar_resumo_b0(resultado_b0: dict[str, Any]) -> str:
    arq = resultado_b0["arquivo"]
    cod = resultado_b0["codigo_modelo"]
    m = resultado_b0["modulo_m"]
    total_e = resultado_b0["total_segmentos_E"]
    tabela = resultado_b0["tabela_classes"]
    val = resultado_b0["validacao_particao"]
    pcp = resultado_b0["casa_dos_pombos"]
    disc = resultado_b0["discussao_b04"]

    # cabecalho e tabela do agrupamento modular (B0.1)
    linhas = [
        "==============================================================================",
        f"CCO EXPLORER -- RESUMO MATEMATICO (MODULO B / PARTE B0 - MOD {m})",
        "==============================================================================",
        f"Arquivo VTK:                  {arq} ({cod})",
        f"Total de segmentos (|E|):     {total_e}",
        f"Modulo de congruencia (m):    {m}",
        "",
        "------------------------------------------------------------------------------",
        f"B0.1 -- AGRUPAMENTO MODULAR C_j = {{i : i ≡ j (mod {m})}}",
        "------------------------------------------------------------------------------",
        f"{'Classe':<8} | {'Resto j':<7} | {'|C_j|':<6} | {'Comp. 3D Medio':<16} | {'Raio Medio':<14} | {'Exemplos (5 primeiros IDs)'}",
        "-" * 92,
    ]

    for item in tabela:
        linhas.append(
            f"{item['classe']:<8} | "
            f"{item['resto_j']:<7} | "
            f"{item['quantidade']:<6} | "
            f"{item['comprimento_3d_medio']:<16.7f} | "
            f"{item['raio_medio']:<14.7f} | "
            f"{item['exemplos_str']}"
        )

    # blocos de validacao da particao (B0.2), Casa dos Pombos (B0.3) e discussao critica (B0.4)
    linhas.extend(
        [
            "",
            "------------------------------------------------------------------------------",
            "B0.2 -- VALIDACAO MATEMATICA DA PARTICAO",
            "------------------------------------------------------------------------------",
            f"Status da Particao:           {val['status']} (valida={val['particao_valida']})",
            f"Disjuncao par a par:          {val['disjuntas_dois_a_dois']} ({val['num_pares_verificados']} pares C_j ∩ C_k = ∅ verificados)",
            f"Soma das cardinalidades:      sum |C_j| = {val['soma_cardinalidades']} == |E| = {val['total_segmentos_E']} ({val['soma_igual_total']})",
            f"Uniao cobre todo E:           |U C_j| = {val['cardinalidade_uniao']} == {val['total_segmentos_E']} ({val['uniao_cobre_universo']})",
            "",
            "------------------------------------------------------------------------------",
            "B0.3 -- PRINCIPIO DA CASA DOS POMBOS GENERALIZADO (PCP)",
            "------------------------------------------------------------------------------",
            f"Pombos (N = |E|):             {pcp['pombos_N']}",
            f"Gavetas (m):                  {pcp['gavetas_m']}",
            f"Limite inferior teorico:      ceil({pcp['pombos_N']} / {pcp['gavetas_m']}) = {pcp['limite_inferior_pcp']}",
            f"Divisao Euclidiana:           {pcp['pombos_N']} = {pcp['gavetas_m']} * {pcp['quociente_euclidiano']} + {pcp['resto_euclidiano']}",
            f"Maior classe observada:       max |C_j| = {pcp['max_observado']} (min |C_j| = {pcp['min_observado']})",
            f"Classes com |C_j| >= {pcp['limite_inferior_pcp']}:      {', '.join(pcp['classes_no_limite'])} ({pcp['qtd_classes_no_limite']} classes)",
            f"Classes com |C_j| <  {pcp['limite_inferior_pcp']}:      {', '.join(pcp['classes_abaixo_limite'])} ({pcp['qtd_classes_abaixo_limite']} classes)",
            f"Confirmacao max |C_j| >= PCP: {pcp['desigualdade_confirmada']} ({pcp['max_observado']} >= {pcp['limite_inferior_pcp']})",
            "",
            "------------------------------------------------------------------------------",
            "B0.4 -- CONSULTA DETERMINISTICA E DISCUSSAO CRITICA",
            "------------------------------------------------------------------------------",
            disc["texto_completo"],
            "==============================================================================",
        ]
    )

    return "\n".join(linhas)


# Exportacao CSV e Resumo Textual da Parte B1 - Trilha 1 (Euclides e TCR)


# Requisito B1 e Saida obrigatoria B - exporta a tabela resumo da Trilha 1 (Nterm128 e Nterm512) em CSV
# arquivo padrao: resultados/b1_trilha1_tcr_resumo.csv
def exportar_resumo_b1_csv(
    resultado_b1: dict[str, Any],
    caminho_saida: str | Path | None = None,
    pasta_saida: str | Path = "resultados",
) -> Path:
    tabela = resultado_b1["tabela_resumo_modelos"]
    # define o caminho de saida e cria a pasta se ainda nao existir
    destino = (
        Path(caminho_saida)
        if caminho_saida is not None
        else Path(pasta_saida) / "b1_trilha1_tcr_resumo.csv"
    )
    destino.parent.mkdir(parents=True, exist_ok=True)

    colunas = [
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

    # escreve o resumo comparativo dos modelos no CSV
    with destino.open("w", newline="", encoding="utf-8") as f_csv:
        escritor = csv.DictWriter(f_csv, fieldnames=colunas)
        escritor.writeheader()
        for item in tabela:
            exemplos = item.get("exemplos_ids", [])
            escritor.writerow(
                {
                    "arquivo": item["arquivo"],
                    "codigo_modelo": item["codigo_modelo"],
                    "total_segmentos_E": item["total_segmentos_E"],
                    "mdc_m1_m2": item["mdc_m1_m2"],
                    "congruencia_equivalente": item["congruencia_equivalente"],
                    "selecionados_duas_congruencias": item[
                        "selecionados_duas_congruencias"
                    ],
                    "selecionados_tcr": item["selecionados_tcr"],
                    "resultados_coincidem": item["resultados_coincidem"],
                    "percentual_selecionado": f"{float(item['percentual_selecionado']):.4f}",
                    "comprimento_3d_medio": f"{float(item['comprimento_3d_medio']):.7f}",
                    "raio_medio": f"{float(item['raio_medio']):.7f}",
                    "comprimento_3d_medio_global": f"{float(item['comprimento_3d_medio_global']):.7f}",
                    "raio_medio_global": f"{float(item['raio_medio_global']):.7f}",
                    "exemplos_ids": " ".join(str(idx) for idx in exemplos),
                }
            )

    return destino


# exporta em CSV todos os segmentos selecionados pela Trilha 1 em um modelo especifico
# arquivo padrao: resultados/b1_trilha1_segmentos_<codigo>.csv
def exportar_segmentos_b1_csv(
    consulta_modelo: dict[str, Any],
    caminho_saida: str | Path | None = None,
    pasta_saida: str | Path = "resultados",
) -> Path:
    codigo_limpo = transformar_nome_do_arquivo(str(consulta_modelo["codigo_modelo"]))
    tcr = consulta_modelo["tcr"]
    m1 = int(tcr["m1"])
    m2 = int(tcr["m2"])
    modulo_M = int(tcr["modulo_equivalente"])

    # define o arquivo de destino e garante que a pasta exista
    destino = (
        Path(caminho_saida)
        if caminho_saida is not None
        else Path(pasta_saida) / f"b1_trilha1_segmentos_{codigo_limpo}.csv"
    )
    destino.parent.mkdir(parents=True, exist_ok=True)

    # monta os nomes dinamicos das colunas de resto (ex: i_mod_4, i_mod_5, i_mod_20)
    col_m1 = f"i_mod_{m1}"
    col_m2 = f"i_mod_{m2}"
    col_M = f"i_mod_{modulo_M}"

    colunas = [
        "id",
        "u",
        "v",
        col_m1,
        col_m2,
        col_M,
        "comprimento_3d",
        "raio",
        "satisfaz_ambas",
        "satisfaz_tcr",
    ]

    # grava linha por linha com os restos e metricas de cada segmento selecionado
    with destino.open("w", newline="", encoding="utf-8") as f_csv:
        escritor = csv.DictWriter(f_csv, fieldnames=colunas)
        escritor.writeheader()
        for item in consulta_modelo["verificacao_segmentos"]:
            escritor.writerow(
                {
                    "id": item["id"],
                    "u": item["u"],
                    "v": item["v"],
                    col_m1: item["i_mod_m1"],
                    col_m2: item["i_mod_m2"],
                    col_M: item["i_mod_M"],
                    "comprimento_3d": f"{float(item['comprimento_3d']):.7f}",
                    "raio": f"{float(item['raio']):.7f}",
                    "satisfaz_ambas": item["satisfaz_ambas"],
                    "satisfaz_tcr": item["satisfaz_tcr"],
                }
            )

    return destino


# formata um resumo textual completo da Parte B1 (Euclides, TCR, consultas e discussao critica)
def formatar_resumo_b1(resultado_b1: dict[str, Any]) -> str:
    tcr = resultado_b1["tcr"]
    euclides = tcr["euclides"]
    bezout = tcr["bezout"]
    tabela = resultado_b1["tabela_resumo_modelos"]
    disc = resultado_b1["discussao_b1"]

    # cabecalho e passos do Algoritmo de Euclides
    linhas = [
        "==============================================================================",
        "CCO EXPLORER -- RESUMO MATEMATICO (MODULO B / PARTE B1 - TRILHA 1: TCR)",
        "==============================================================================",
        f"Trilha escolhida:             {resultado_b1['trilha']}",
        f"Sistema simultaneo:           {tcr['expressao_sistema']}",
        f"Congruencia equivalente:      {tcr['expressao_equivalente']}",
        "",
        "------------------------------------------------------------------------------",
        f"1. ALGORITMO DE EUCLIDES PARA mdc({tcr['m1']}, {tcr['m2']})",
        "------------------------------------------------------------------------------",
    ]
    linhas.extend(euclides["passos_texto"])

    # resultado de Euclides/Bezout e passo a passo do TCR
    linhas.extend(
        [
            f"Resultado:                    mdc({tcr['m1']}, {tcr['m2']}) = {euclides['mdc']} (coprimos={euclides['coprimos']})",
            f"Identidade de Bezout:         {bezout['identidade_bezout']} (verificada={bezout['verificacao_bezout']})",
            "",
            "------------------------------------------------------------------------------",
            "2. RESOLUCAO PELO TEOREMA CHINES DO RESTO (TCR)",
            "------------------------------------------------------------------------------",
        ]
    )
    linhas.extend(tcr["passos_resolucao"])

    # tabela comparativa das consultas em Nterm128 e Nterm512
    linhas.extend(
        [
            f"Solucao validada:             {tcr['solucao_valida']} ({tcr['expressao_equivalente']})",
            "",
            "------------------------------------------------------------------------------",
            "3. CONSULTAS EM Nterm128 E Nterm512 (DUAS CONGRUENCIAS vs. TCR)",
            "------------------------------------------------------------------------------",
            (
                f"{'Modelo':<10} | {'|E|':<5} | {'2 Cong.':<7} | {'TCR':<5} | "
                f"{'Coincide':<8} | {'Comp. 3D Medio':<14} | {'Raio Medio':<12} | {'Primeiros IDs'}"
            ),
            "-" * 96,
        ]
    )

    for item in tabela:
        linhas.append(
            f"{item['codigo_modelo']:<10} | "
            f"{item['total_segmentos_E']:<5} | "
            f"{item['selecionados_duas_congruencias']:<7} | "
            f"{item['selecionados_tcr']:<5} | "
            f"{str(item['resultados_coincidem']):<8} | "
            f"{item['comprimento_3d_medio']:<14.7f} | "
            f"{item['raio_medio']:<12.7f} | "
            f"{item['exemplos_str']}"
        )

    # fechamento com validacao global e discussao critica obrigatoria
    linhas.extend(
        [
            "",
            f"Validacao global B1 (T7):     todos_coincidem={resultado_b1['todos_coincidem']}",
            "",
            "------------------------------------------------------------------------------",
            "4. JUSTIFICATIVA DA TRILHA E CRITERIO DE PERTINENCIA (SAIDA B)",
            "------------------------------------------------------------------------------",
            disc["texto_completo"],
            "==============================================================================",
        ]
    )

    return "\n".join(linhas)


# ponto de entrada via terminal para rodar o Modulo B (Parte B0 e Parte B1 - Trilha 1)
# exporta os CSVs em resultados/ e imprime os resumos matematicos na tela
def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "CCO Explorer — Módulo B (Teoria dos Números: Parte B0 + Parte B1 Trilha 1 TCR)"
        )
    )
    parser.add_argument(
        "--entrada",
        type=str,
        default="dados_modelos3D/",
        help="Caminho relativo da pasta com os modelos VTK (padrão: dados_modelos3D/)",
    )
    parser.add_argument(
        "--modelo",
        type=str,
        default="tree3D_Nterm128.vtk",
        help="Nome do modelo VTK para a Parte B0 (padrão: tree3D_Nterm128.vtk)",
    )
    parser.add_argument(
        "--modulo",
        type=int,
        default=7,
        help="Módulo m para as classes de resíduos da Parte B0 (padrão: 7)",
    )
    parser.add_argument(
        "--trilha",
        type=str,
        default="crt",
        choices=["crt", "tcr", "trilha1", "nenhuma"],
        help="Trilha eletiva da Parte B1 a executar (padrão: crt — Trilha 1 Euclides e TCR)",
    )
    parser.add_argument(
        "--saida",
        type=str,
        default="resultados",
        help="Pasta de saída para os arquivos CSV (padrão: resultados)",
    )
    args = parser.parse_args()

    # executa a Parte B0 no modelo escolhido e exporta o CSV das classes modulares
    resultado_b0 = processar_parte_b0_modelo(
        modelo_ou_arquivo=args.modelo,
        pasta_modelos=args.entrada,
        m=args.modulo,
    )
    caminho_csv_b0 = exportar_classes_modulares_csv(
        resultado_b0,
        pasta_saida=args.saida,
    )

    print(formatar_resumo_b0(resultado_b0))
    print(f"\nTabela B0.1 exportada com sucesso em: {caminho_csv_b0}")

    # se a trilha eletiva nao foi desativada, executa a Parte B1 (TCR) e exporta os CSVs
    if args.trilha != "nenhuma":
        resultado_b1 = processar_parte_b1_modelos(pasta_modelos=args.entrada)
        caminho_csv_b1_resumo = exportar_resumo_b1_csv(
            resultado_b1,
            pasta_saida=args.saida,
        )
        caminhos_segmentos_b1: list[Path] = []
        for consulta in resultado_b1["consultas_por_modelo"].values():
            caminhos_segmentos_b1.append(
                exportar_segmentos_b1_csv(
                    consulta,
                    pasta_saida=args.saida,
                )
            )

        print("\n" + formatar_resumo_b1(resultado_b1))
        print(f"\nResumo B1 (Trilha 1) exportado com sucesso em: {caminho_csv_b1_resumo}")
        for caminho_seg in caminhos_segmentos_b1:
            print(f"Segmentos selecionados B1 exportados em: {caminho_seg}")


if __name__ == "__main__":
    main()
