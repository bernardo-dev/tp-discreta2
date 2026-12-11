# Modulo B1 - Trilha 1: Algoritmo de Euclides e Teorema Chines do Resto (TCR)
# Feito por Bernardo Sant' Anna Costa
# usa apenas estruturas basicas do Python para calcular mdc, inverso modular, resolver o TCR
# (padrao: i ≡ 1 mod 4 e i ≡ 2 mod 5) e validar a equivalencia das consultas em Nterm128 e Nterm512

from __future__ import annotations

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

# tenta importar via pacote relativo; se rodar direto, importa local
try:
    from .b0_1_agrupamento_modular import calcular_medias_geometricas_classe
except ImportError:
    from b0_1_agrupamento_modular import calcular_medias_geometricas_classe


# parametros padrao da Trilha 1 do enunciado: i ≡ 1 (mod 4) e i ≡ 2 (mod 5)
CONGRUENCIA_PADRAO_R1: int = 1
CONGRUENCIA_PADRAO_M1: int = 4
CONGRUENCIA_PADRAO_R2: int = 2
CONGRUENCIA_PADRAO_M2: int = 5

# modelos obrigatorios para a Parte B1 segundo o enunciado
MODELOS_OBRIGATORIOS_B1: tuple[str, ...] = (
    "tree3D_Nterm128.vtk",
    "tree3D_Nterm512.vtk",
)


# 1. Algoritmo de Euclides, Euclides Estendido e Inverso Modular


# calcula mdc(a, b) pelo Algoritmo de Euclides e registra cada divisao euclidiana ate o resto zerar
# retorna um dicionario com o mdc, se sao coprimos e todos os passos executados
def algoritmo_euclides(a: int, b: int) -> dict[str, Any]:
    # valida se a e b sao inteiros e se nao sao ambos zero
    if not isinstance(a, int) or not isinstance(b, int):
        raise ValueError("Os parâmetros a e b devem ser inteiros.")
    if a == 0 and b == 0:
        raise ValueError("mdc(0, 0) é indefinido.")

    # usa valores absolutos e coloca o maior como dividendo inicial
    abs_a = abs(a)
    abs_b = abs(b)
    trocou_ordem = abs_a < abs_b
    dividendo, divisor = (abs_b, abs_a) if trocou_ordem else (abs_a, abs_b)

    passos: list[dict[str, Any]] = []
    numero_passo = 0

    # aplica a divisao euclidiana repetidamente ate o divisor chegar em zero
    while divisor != 0:
        numero_passo += 1
        quociente = dividendo // divisor
        resto = dividendo % divisor
        equacao = f"{dividendo} = {quociente} × {divisor} + {resto}"
        passos.append(
            {
                "passo": numero_passo,
                "dividendo": dividendo,
                "divisor": divisor,
                "quociente": quociente,
                "resto": resto,
                "equacao": equacao,
            }
        )
        dividendo, divisor = divisor, resto

    # o ultimo divisor nao-nulo (agora em dividendo) e o mdc
    mdc = dividendo
    passos_texto = [p["equacao"] for p in passos]
    linhas_resumo = list(passos_texto)
    linhas_resumo.append(f"mdc({a}, {b}) = {mdc}")

    return {
        "a": a,
        "b": b,
        "trocou_ordem_inicial": trocou_ordem,
        "mdc": mdc,
        "coprimos": mdc == 1,
        "passos": passos,
        "passos_texto": passos_texto,
        "resumo_passos": "\n".join(linhas_resumo),
    }


# executa o Algoritmo de Euclides Estendido iterativamente para achar x e y da Identidade de Bezout:
# a * x + b * y = mdc(a, b)
def algoritmo_euclides_estendido(a: int, b: int) -> dict[str, Any]:
    if not isinstance(a, int) or not isinstance(b, int):
        raise ValueError("Os parâmetros a e b devem ser inteiros.")
    if a == 0 and b == 0:
        raise ValueError("mdc(0, 0) é indefinido.")

    # inicializa restos e coeficientes de Bezout (s para a, t para b)
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    iteracoes: list[dict[str, int]] = []
    passo = 0
    # atualiza restos e coeficientes a cada divisao inteira
    while r != 0:
        passo += 1
        quociente = old_r // r
        old_r, r = r, old_r - quociente * r
        old_s, s = s, old_s - quociente * s
        old_t, t = t, old_t - quociente * t
        iteracoes.append(
            {
                "passo": passo,
                "quociente": quociente,
                "r": old_r,
                "s": old_s,
                "t": old_t,
            }
        )

    # garante que o mdc retornado seja positivo ajustando os sinais se necessario
    if old_r < 0:
        old_r = -old_r
        old_s = -old_s
        old_t = -old_t

    # confere se a identidade a*x + b*y == mdc realmente fecha
    verificacao = (a * old_s + b * old_t) == old_r

    return {
        "a": a,
        "b": b,
        "mdc": old_r,
        "coeficiente_x": old_s,
        "coeficiente_y": old_t,
        "identidade_bezout": f"{a} × ({old_s}) + {b} × ({old_t}) = {old_r}",
        "verificacao_bezout": verificacao,
        "iteracoes": iteracoes,
    }


# calcula o inverso modular de a modulo m (o unico inv em {0..m-1} tal que a * inv ≡ 1 mod m)
# usa o Algoritmo de Euclides Estendido para encontrar o coeficiente de Bezout
def calcular_inverso_modular(a: int, m: int) -> dict[str, Any]:
    if m <= 1:
        raise ValueError(f"O módulo m deve ser maior que 1 (recebido: {m}).")

    # so existe inverso modular se a e m forem coprimos (mdc == 1)
    estendido = algoritmo_euclides_estendido(a % m, m)
    if estendido["mdc"] != 1:
        raise ValueError(
            f"Não existe inverso modular de {a} módulo {m}, pois "
            f"mdc({a}, {m}) = {estendido['mdc']} != 1."
        )

    # normaliza o inverso para ficar entre 0 e m - 1 e confere o produto modulo m
    inverso = estendido["coeficiente_x"] % m
    verificacao = ((a * inverso) % m) == 1

    return {
        "a": a,
        "modulo_m": m,
        "inverso": inverso,
        "verificacao": verificacao,
        "expressao": f"{a} × {inverso} = {a * inverso} ≡ {(a * inverso) % m} (mod {m})",
        "bezout": estendido,
    }


# 2. Resolucao do Sistema pelo Teorema Chines do Resto (TCR)


# Requisito B1 - resolve o sistema de duas congruencias simultaneas:
# i ≡ r1 (mod m1) e i ≡ r2 (mod m2)
# confere mdc(m1, m2) = 1 com Euclides e encontra a congruencia unica i ≡ r_eq (mod m1 * m2)
# tambem faz conferencia cruzada pelo metodo de substituicao
def resolver_teorema_chines_resto(
    r1: int = CONGRUENCIA_PADRAO_R1,
    m1: int = CONGRUENCIA_PADRAO_M1,
    r2: int = CONGRUENCIA_PADRAO_R2,
    m2: int = CONGRUENCIA_PADRAO_M2,
) -> dict[str, Any]:
    # valida se os dois modulos sao maiores que 1
    if m1 <= 1 or m2 <= 1:
        raise ValueError(
            f"Os módulos m1 e m2 devem ser inteiros maiores que 1 (recebido: m1={m1}, m2={m2})."
        )

    # garante que os restos estejam reduzidos nos seus respectivos modulos
    r1_norm = r1 % m1
    r2_norm = r2 % m2

    # verifica coprimalidade entre m1 e m2 antes de aplicar o TCR
    euclides = algoritmo_euclides(m1, m2)
    bezout = algoritmo_euclides_estendido(m1, m2)

    if not euclides["coprimos"]:
        raise ValueError(
            f"O Teorema Chinês do Resto requer módulos coprimos, mas "
            f"mdc({m1}, {m2}) = {euclides['mdc']} != 1."
        )

    # construcao classica do Teorema Chines do Resto:
    # M = m1 * m2; M1 = M / m1 = m2; M2 = M / m2 = m1
    # y1 = M1^(-1) mod m1; y2 = M2^(-1) mod m2
    # x = (r1 * M1 * y1 + r2 * M2 * y2) mod M
    modulo_M = m1 * m2
    M1 = modulo_M // m1
    M2 = modulo_M // m2

    inv_M1 = calcular_inverso_modular(M1, m1)
    inv_M2 = calcular_inverso_modular(M2, m2)
    y1 = inv_M1["inverso"]
    y2 = inv_M2["inverso"]

    termo_1 = r1_norm * M1 * y1
    termo_2 = r2_norm * M2 * y2
    combinacao_bruta = termo_1 + termo_2
    resto_equivalente = combinacao_bruta % modulo_M

    # conferencia cruzada pelo metodo de substituicao:
    # i = r1 + m1 * k  =>  m1 * k ≡ (r2 - r1) (mod m2)
    # k ≡ (r2 - r1) * m1^(-1) (mod m2)
    inv_m1_mod_m2 = calcular_inverso_modular(m1, m2)
    diferenca_mod_m2 = (r2_norm - r1_norm) % m2
    k_substituicao = (diferenca_mod_m2 * inv_m1_mod_m2["inverso"]) % m2
    solucao_substituicao = (r1_norm + m1 * k_substituicao) % modulo_M

    # verifica se o resto encontrado satisfaz as duas congruencias e bate com a substituicao
    satisfaz_congruencia_1 = (resto_equivalente % m1) == r1_norm
    satisfaz_congruencia_2 = (resto_equivalente % m2) == r2_norm
    metodos_coincidem = resto_equivalente == solucao_substituicao
    solucao_valida = (
        satisfaz_congruencia_1 and satisfaz_congruencia_2 and metodos_coincidem
    )

    # lista passo a passo da resolucao para exibir no terminal e na interface
    passos_resolucao = [
        f"1. Verificação de coprimalidade (Euclides): mdc({m1}, {m2}) = {euclides['mdc']} (coprimos).",
        f"2. Módulo combinado: M = {m1} × {m2} = {modulo_M}, com M1 = M/{m1} = {M1} e M2 = M/{m2} = {M2}.",
        f"3. Inverso modular de M1 = {M1} (mod {m1}): y1 = {y1}, pois {inv_M1['expressao']}.",
        f"4. Inverso modular de M2 = {M2} (mod {m2}): y2 = {y2}, pois {inv_M2['expressao']}.",
        (
            f"5. Fórmula do TCR: x ≡ ({r1_norm}×{M1}×{y1}) + ({r2_norm}×{M2}×{y2}) = "
            f"{termo_1} + {termo_2} = {combinacao_bruta} ≡ {resto_equivalente} (mod {modulo_M})."
        ),
        (
            f"6. Conferência por substituição: i = {r1_norm} + {m1}k ⇒ "
            f"{m1}k ≡ {diferenca_mod_m2} (mod {m2}) ⇒ k ≡ {k_substituicao} (mod {m2}) ⇒ "
            f"i = {r1_norm} + {m1}×{k_substituicao} = {solucao_substituicao} (mod {modulo_M})."
        ),
    ]

    # retorna todos os valores intermediarios e a solucao validada do TCR
    return {
        "r1": r1_norm,
        "m1": m1,
        "r2": r2_norm,
        "m2": m2,
        "euclides": euclides,
        "bezout": bezout,
        "modulo_equivalente": modulo_M,
        "resto_equivalente": resto_equivalente,
        "M1": M1,
        "M2": M2,
        "inverso_M1_mod_m1": inv_M1,
        "inverso_M2_mod_m2": inv_M2,
        "y1": y1,
        "y2": y2,
        "termo_1": termo_1,
        "termo_2": termo_2,
        "combinacao_bruta": combinacao_bruta,
        "diferenca_mod_m2": diferenca_mod_m2,
        "inverso_m1_mod_m2": inv_m1_mod_m2,
        "k_substituicao": k_substituicao,
        "solucao_substituicao": solucao_substituicao,
        "satisfaz_congruencia_1": satisfaz_congruencia_1,
        "satisfaz_congruencia_2": satisfaz_congruencia_2,
        "metodos_coincidem": metodos_coincidem,
        "solucao_valida": solucao_valida,
        "expressao_sistema": f"i ≡ {r1_norm} (mod {m1}) e i ≡ {r2_norm} (mod {m2})",
        "expressao_equivalente": f"i ≡ {resto_equivalente} (mod {modulo_M})",
        "passos_resolucao": passos_resolucao,
    }


# 3. Consultas Simultaneas vs. Congruencia Equivalente e Medias Geometricas


# Requisito B1 - seleciona os segmentos usando as duas estrategias pedidas na Trilha 1:
# 1. direto pelas duas congruencias simultaneas (i % m1 == r1 e i % m2 == r2)
# 2. pela congruencia unica equivalente obtida pelo TCR (i % (m1 * m2) == resto_equivalente)
# confere se as duas listas coincidem exatamente e calcula comprimento medio e raio medio
def consultar_segmentos_trilha1(
    segmentos: list[dict[str, Any]],
    r1: int = CONGRUENCIA_PADRAO_R1,
    m1: int = CONGRUENCIA_PADRAO_M1,
    r2: int = CONGRUENCIA_PADRAO_R2,
    m2: int = CONGRUENCIA_PADRAO_M2,
    nome_arquivo: str = "tree3D_Nterm128.vtk",
    codigo_modelo: str | None = None,
    tcr: dict[str, Any] | None = None,
) -> dict[str, Any]:
    # aproveita a resolucao do TCR se ja tiver sido calculada, senao resolve agora
    resolucao_tcr = (
        tcr
        if tcr is not None
        else resolver_teorema_chines_resto(r1=r1, m1=m1, r2=r2, m2=m2)
    )

    r1_norm = int(resolucao_tcr["r1"])
    m1_val = int(resolucao_tcr["m1"])
    r2_norm = int(resolucao_tcr["r2"])
    m2_val = int(resolucao_tcr["m2"])
    modulo_M = int(resolucao_tcr["modulo_equivalente"])
    resto_eq = int(resolucao_tcr["resto_equivalente"])

    # estrategia 1: filtra os segmentos testando as duas congruencias ao mesmo tempo
    segmentos_duas: list[dict[str, Any]] = []
    ids_duas: list[int] = []

    for indice_ordem, seg in enumerate(segmentos):
        seg_id = int(seg.get("id", indice_ordem))
        if (seg_id % m1_val) == r1_norm and (seg_id % m2_val) == r2_norm:
            segmentos_duas.append(seg)
            ids_duas.append(seg_id)

    # estrategia 2: filtra os segmentos usando apenas a congruencia unica do TCR
    segmentos_tcr: list[dict[str, Any]] = []
    ids_tcr: list[int] = []

    for indice_ordem, seg in enumerate(segmentos):
        seg_id = int(seg.get("id", indice_ordem))
        if (seg_id % modulo_M) == resto_eq:
            segmentos_tcr.append(seg)
            ids_tcr.append(seg_id)

    # verifica se ambas as estrategias devolveram exatamente os mesmos IDs na mesma ordem
    resultados_coincidem = (ids_duas == ids_tcr) and (set(ids_duas) == set(ids_tcr))

    # calcula comprimento medio e raio medio da amostra selecionada e do modelo inteiro
    medias_duas = calcular_medias_geometricas_classe(segmentos_duas)
    medias_tcr = calcular_medias_geometricas_classe(segmentos_tcr)
    medias_globais = calcular_medias_geometricas_classe(segmentos)

    # monta uma lista detalhada conferindo os restos mod m1, mod m2 e mod M de cada segmento selecionado
    verificacao_segmentos: list[dict[str, Any]] = []
    for seg in segmentos_tcr:
        seg_id = int(seg["id"])
        mod_m1 = seg_id % m1_val
        mod_m2 = seg_id % m2_val
        mod_M = seg_id % modulo_M
        verificacao_segmentos.append(
            {
                "id": seg_id,
                "u": int(seg["u"]),
                "v": int(seg["v"]),
                "i_mod_m1": mod_m1,
                "i_mod_m2": mod_m2,
                "i_mod_M": mod_M,
                "comprimento_3d": float(seg["comprimento_3d"]),
                "raio": float(seg["raio"]),
                "satisfaz_ambas": (mod_m1 == r1_norm and mod_m2 == r2_norm),
                "satisfaz_tcr": (mod_M == resto_eq),
            }
        )

    codigo = (
        codigo_modelo
        if codigo_modelo is not None
        else transformar_nome_do_arquivo(nome_arquivo)
    )
    total_segmentos = len(segmentos)
    qtd_selecionados = len(ids_tcr)
    percentual_selecionado = (
        (qtd_selecionados / total_segmentos) * 100.0 if total_segmentos > 0 else 0.0
    )

    # retorna o dicionario completo com a comparacao das duas consultas e as medias
    return {
        "arquivo": Path(nome_arquivo).name,
        "codigo_modelo": codigo,
        "total_segmentos_E": total_segmentos,
        "tcr": resolucao_tcr,
        "ids_duas_congruencias": ids_duas,
        "ids_congruencia_equivalente": ids_tcr,
        "quantidade_duas_congruencias": len(ids_duas),
        "quantidade_tcr": qtd_selecionados,
        "quantidade_selecionados": qtd_selecionados,
        "percentual_selecionado": percentual_selecionado,
        "resultados_coincidem": resultados_coincidem,
        "comprimento_3d_medio": medias_tcr["comprimento_3d_medio"],
        "raio_medio": medias_tcr["raio_medio"],
        "comprimento_3d_medio_duas": medias_duas["comprimento_3d_medio"],
        "raio_medio_duas": medias_duas["raio_medio"],
        "comprimento_3d_soma": medias_tcr["comprimento_3d_soma"],
        "raio_soma": medias_tcr["raio_soma"],
        "comprimento_3d_medio_global": medias_globais["comprimento_3d_medio"],
        "raio_medio_global": medias_globais["raio_medio"],
        "exemplos_ids": ids_tcr[:5],
        "exemplos_str": ", ".join(str(idx) for idx in ids_tcr[:5]),
        "segmentos_selecionados": segmentos_tcr,
        "verificacao_segmentos": verificacao_segmentos,
    }


# 4. Discussao Critica Obrigatoria (Criterio de Pertinencia e Saida B)


# Saida obrigatoria B - monta os textos de justificativa da escolha da Trilha 1,
# o significado computacional da consulta pelo TCR e a nota critica sobre limitacao anatomica
def gerar_discussao_critica_b1(
    r1: int = CONGRUENCIA_PADRAO_R1,
    m1: int = CONGRUENCIA_PADRAO_M1,
    r2: int = CONGRUENCIA_PADRAO_R2,
    m2: int = CONGRUENCIA_PADRAO_M2,
    resto_equivalente: int = 17,
    modulo_equivalente: int = 20,
) -> dict[str, str]:
    # parte 1: explica por que a Trilha 1 (Euclides e TCR) foi escolhida
    justificativa_trilha = (
        f"A Trilha 1 (Algoritmo de Euclides e Teorema Chinês do Resto — recomendada pelo "
        f"enunciado) foi escolhida por articular diretamente três pilares de Teoria dos "
        f"Números: verificação de coprimalidade via Algoritmo de Euclides (mdc({m1}, {m2}) = 1), "
        f"cálculo de inverso modular e redução de um sistema de congruências simultâneas "
        f"(i ≡ {r1} (mod {m1}) e i ≡ {r2} (mod {m2})) a uma única classe equivalente "
        f"i ≡ {resto_equivalente} (mod {modulo_equivalente}). Essa redução permite validar "
        f"a equivalência matemática entre duas implementações computacionais distintas."
    )

    # parte 2: explica o ganho computacional de reduzir duas congruencias em uma so
    significado_computacional = (
        f"Do ponto de vista computacional, o Teorema Chinês do Resto transforma uma consulta "
        f"composta por duas restrições modulares em uma única condição modular de passo fixo "
        f"({resto_equivalente}, {resto_equivalente + modulo_equivalente}, "
        f"{resto_equivalente + 2 * modulo_equivalente}, ...). Isso oferece seleção determinística, "
        f"100% reprodutível entre execuções e verificável cruzadamente, selecionando cerca de "
        f"1/{modulo_equivalente} ({100.0 / modulo_equivalente:.1f}%) dos registros de cada arquivo VTK."
    )

    # parte 3: registra a limitacao fisiologica (id i e apenas a ordem no arquivo VTK)
    limitacao_fisiologica = (
        "NOTA CRÍTICA (CRITÉRIO DE PERTINÊNCIA E LIMITAÇÃO ANATÔMICA): "
        "Os identificadores i ∈ {0, 1, ..., |E| - 1} são rótulos computacionais "
        "determinados exclusivamente pela ordem de armazenamento das linhas na seção "
        "`LINES` do arquivo VTK durante a construção da rede pelo método CCO. "
        f"Portanto, os segmentos da classe i ≡ {resto_equivalente} (mod {modulo_equivalente}) "
        "constituem apenas uma amostra sistemática de registros para consulta e validação "
        "reprodutível: NÃO se pode concluir que essa classe modular possua propriedades "
        "fisiológicas, hemodinâmicas ou anatômicas especiais. Eventuais diferenças entre "
        "o comprimento médio ou o raio médio da amostra selecionada e as médias globais "
        "do modelo refletem apenas variabilidade amostral sobre a ordenação do arquivo."
    )

    # junta as tres partes em um texto completo pronto para exibicao
    texto_completo = (
        f"1. Justificativa da Trilha 1 (Euclides e TCR):\n"
        f"   {justificativa_trilha}\n\n"
        f"2. Significado Computacional da Consulta Equivalente:\n"
        f"   {significado_computacional}\n\n"
        f"3. {limitacao_fisiologica}"
    )

    return {
        "justificativa_trilha": justificativa_trilha,
        "significado_computacional": significado_computacional,
        "limitacao_fisiologica": limitacao_fisiologica,
        "texto_completo": texto_completo,
    }


# 5. Pipeline Completo da Parte B1 (Nterm128 e Nterm512)


# executa todo o fluxo da Parte B1 (Trilha 1) para os modelos obrigatorios (Nterm128 e Nterm512):
# resolve o TCR, carrega cada modelo pelo Modulo A, compara as duas estrategias de selecao
# e devolve a tabela resumo e a discussao critica em formato de dicionario
def processar_parte_b1_modelos(
    pasta_modelos: str | Path = "dados_modelos3D/",
    modelos_nomes: tuple[str, ...] = MODELOS_OBRIGATORIOS_B1,
    r1: int = CONGRUENCIA_PADRAO_R1,
    m1: int = CONGRUENCIA_PADRAO_M1,
    r2: int = CONGRUENCIA_PADRAO_R2,
    m2: int = CONGRUENCIA_PADRAO_M2,
) -> dict[str, Any]:
    # resolve o TCR uma unica vez para reaproveitar nos modelos
    tcr = resolver_teorema_chines_resto(r1=r1, m1=m1, r2=r2, m2=m2)
    diretorio = resolver_pasta_modelos(pasta_modelos)

    consultas_por_modelo: dict[str, dict[str, Any]] = {}
    tabela_resumo_modelos: list[dict[str, Any]] = []

    # percorre cada modelo informado (por padrao Nterm128 e Nterm512)
    for nome_arq in modelos_nomes:
        caminho_informado = Path(nome_arq)
        # aceita tanto um caminho direto no disco quanto so o nome/codigo do modelo
        if caminho_informado.exists() and caminho_informado.is_file():
            caminho_vtk = caminho_informado
        else:
            nome_final = caminho_informado.name
            if not nome_final.endswith(".vtk"):
                codigo = transformar_nome_do_arquivo(nome_final)
                nome_final = f"tree3D_{codigo}.vtk"
            caminho_vtk = diretorio / nome_final

        # processa o arquivo no Modulo A e roda as consultas da Trilha 1
        modelo_a = processar_modelo_vtk(caminho_vtk)
        consulta = consultar_segmentos_trilha1(
            segmentos=modelo_a["segmentos"],
            r1=r1,
            m1=m1,
            r2=r2,
            m2=m2,
            nome_arquivo=modelo_a["arquivo"],
            codigo_modelo=modelo_a["codigo_modelo"],
            tcr=tcr,
        )
        consulta["modelo_a"] = modelo_a
        consultas_por_modelo[modelo_a["codigo_modelo"]] = consulta

        # adiciona uma linha resumida na tabela comparativa dos modelos
        tabela_resumo_modelos.append(
            {
                "arquivo": consulta["arquivo"],
                "codigo_modelo": consulta["codigo_modelo"],
                "total_segmentos_E": consulta["total_segmentos_E"],
                "mdc_m1_m2": tcr["euclides"]["mdc"],
                "congruencia_equivalente": tcr["expressao_equivalente"],
                "selecionados_duas_congruencias": consulta["quantidade_duas_congruencias"],
                "selecionados_tcr": consulta["quantidade_tcr"],
                "resultados_coincidem": consulta["resultados_coincidem"],
                "percentual_selecionado": consulta["percentual_selecionado"],
                "comprimento_3d_medio": consulta["comprimento_3d_medio"],
                "raio_medio": consulta["raio_medio"],
                "comprimento_3d_medio_global": consulta["comprimento_3d_medio_global"],
                "raio_medio_global": consulta["raio_medio_global"],
                "exemplos_ids": consulta["exemplos_ids"],
                "exemplos_str": consulta["exemplos_str"],
            }
        )

    # verifica se a equivalencia fechou em todos os modelos e gera a discussao critica
    todos_coincidem = all(
        item["resultados_coincidem"] for item in tabela_resumo_modelos
    )
    discussao_b1 = gerar_discussao_critica_b1(
        r1=tcr["r1"],
        m1=tcr["m1"],
        r2=tcr["r2"],
        m2=tcr["m2"],
        resto_equivalente=tcr["resto_equivalente"],
        modulo_equivalente=tcr["modulo_equivalente"],
    )

    return {
        "trilha": "Trilha 1 — Algoritmo de Euclides e Teorema Chinês do Resto",
        "codigo_trilha": "trilha1_tcr",
        "pasta_modelos": str(diretorio),
        "tcr": tcr,
        "consultas_por_modelo": consultas_por_modelo,
        "tabela_resumo_modelos": tabela_resumo_modelos,
        "todos_coincidem": todos_coincidem,
        "discussao_b1": discussao_b1,
    }
