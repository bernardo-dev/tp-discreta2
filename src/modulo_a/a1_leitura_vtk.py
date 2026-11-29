# Modulo A1 - Leitura e modelagem dos arquivos VTK
# Feito por Bernado Sant' Anna Costa

from __future__ import annotations

from pathlib import Path
from typing import Any

# A1. Leitura e Modelagem Discreta dos Arquivos VTK

# Ordem dos 6 arquivos VTK fornecidos na pasta zip
ARQUIVOS_MODELOS_VTK: tuple[str, ...] = (
    "tree3D_Nterm016.vtk",
    "tree3D_Nterm032.vtk",
    "tree3D_Nterm064.vtk",
    "tree3D_Nterm128.vtk",
    "tree3D_Nterm256.vtk",
    "tree3D_Nterm512.vtk",
)

# Tabela 1 de referência oficial do enunciado do TP para conferência estrutural
# nterm = quantidade de terminais
# V = quantidade de vértices (vertices)
# E = quantidade de segmentos (edges)
# T = quantidade de terminais (out_degree == 0)
# B = quantidade de bifurcações (out_degree == 2)
TABELA_REFERENCIA: dict[str, dict[str, int]] = {
    "tree3D_Nterm016.vtk": {"nterm": 16, "V": 32, "E": 31, "T": 16, "B": 15},
    "tree3D_Nterm032.vtk": {"nterm": 32, "V": 64, "E": 63, "T": 32, "B": 31},
    "tree3D_Nterm064.vtk": {"nterm": 64, "V": 128, "E": 127, "T": 64, "B": 63},
    "tree3D_Nterm128.vtk": {"nterm": 128, "V": 256, "E": 255, "T": 128, "B": 127},
    "tree3D_Nterm256.vtk": {"nterm": 256, "V": 512, "E": 511, "T": 256, "B": 255},
    "tree3D_Nterm512.vtk": {"nterm": 512, "V": 1024, "E": 1023, "T": 512, "B": 511},
}


# transforma o nome do arquivo vtk em um codigo curto, tipo Nterm016
def transformar_nome_do_arquivo(nome_arquivo: str) -> str:
    nome_limpo = Path(nome_arquivo).stem
    # Remover prefixo tree3D_ se presente, mantendo apenas o código curto
    if nome_limpo.startswith("tree3D_"):
        return nome_limpo.replace("tree3D_", "", 1)
    return nome_limpo


# retorna os valores de referncia que foram fornecidos na tabela 1 do enunciado de acordo com o nome do arquivo
# retorna em formato de dicionario
def obter_referencia_modelo(nome_modelo_ou_arquivo: str) -> dict[str, int] | None:
    nome = Path(nome_modelo_ou_arquivo).name
    # Verifica se o nome base esta na TABELA_REFERENCIA
    if nome in TABELA_REFERENCIA:
        return dict(TABELA_REFERENCIA[nome])
    # Se nao tenta transformar o nome base em codigo curto e verifica de novo
    codigo = transformar_nome_do_arquivo(nome)
    arquivo = f"tree3D_{codigo}.vtk"
    if arquivo in TABELA_REFERENCIA:
        return dict(TABELA_REFERENCIA[arquivo])

    return None

# encontra o caminho relativo da pasta que contem os arquivos modelos .vtk
# independente em qual computador rodar
# se tiver o diretorio padrao data/dados_modelos3D como foi fornecido no enunciado retorna ele
def resolver_pasta_modelos(pasta_modelos: str | Path = "dados_modelos3D/") -> Path:
    caminho = Path(pasta_modelos)
    # se o caminho existe e for um diretorio valido
    if caminho.exists() and caminho.is_dir():
        return caminho

    # se a pasta passada data tem o diretorio que foi passado
    alternativa_data = Path("data") / caminho
    if alternativa_data.exists() and alternativa_data.is_dir():
        return alternativa_data

    # se a pasta padrao data/dados_modelos3D existe
    alternativa_Padrao = Path("data") / "dados_modelos3D"
    if caminho.name == "dados_modelos3D" and alternativa_Padrao.exists():
        return alternativa_Padrao

    # se nenhuma das opcoes for verdadeira entao retorna o caminho original passado
    return caminho

# lista os arquivos .vtk que forem encontrados na pasta passada
# aqui escolhi tentar organizar pela ordem que os arquivos do enunciado aparecem primeiro
# e depois aparecem os outros arquivos extras se existir algum
def listar_arquivos_vtk(pasta_modelos: str | Path = "dados_modelos3D/") -> list[Path]:
    diretorio = resolver_pasta_modelos(pasta_modelos)
    # Verifica se o diretorio existe e for valido
    if not diretorio.exists() or not diretorio.is_dir():
        return []

    # Lista os arquivos .vtk na ordem dos modelos fornecidos no enunciado
    # e adiciona quaisquer arquivos extras encontrados na pasta

    arquivos_ordenados: list[Path] = []
    nomes_adicionados: set[str] = set()

    # Adiciona os arquivos na ordem dos modelos que está no enunciado
    for nome in ARQUIVOS_MODELOS_VTK:
        caminho_arquivo = diretorio / nome
        if caminho_arquivo.exists() and caminho_arquivo.is_file():
            arquivos_ordenados.append(caminho_arquivo)
            nomes_adicionados.add(caminho_arquivo.name)

    # Adiciona qualquer arquivo .vtk restante encontrados na pasta
    for arquivo_extra in sorted(diretorio.glob("*.vtk")):
        if arquivo_extra.name not in nomes_adicionados:
            arquivos_ordenados.append(arquivo_extra)

    return arquivos_ordenados

# Requisito A1 - faz a leitura do conteudo de um arquivo .vtk no formato ASCII
# dataset polydata usando apenas estruturas basicas do Python
def ler_conteudo_vtk(
    conteudo: str,
    nome_arquivo: str = "modelo.vtk",
) -> dict[str, Any]:
    # int | None = None a variavel pode ser do tipo int ou None. Se for None tem o valor padrao de None
    num_pontos_declarado: int | None = None
    num_linhas_declarado: int | None = None
    num_cell_data_declarado: int | None = None

    coordenadas: list[float] = []
    linhas_lidas: list[tuple[int, int, int]] = []
    linhas_ruins: list[str] = []
    raios: list[float] = []

    secao = ""

    # Percorre o arquivo linha por linha ignorando linhas vazias e comentarios em #
    for linha_bruta in conteudo.splitlines():
        linha = linha_bruta.strip()
        if not linha or linha.startswith("#"):
            continue

        # Divide a linha em partes
        partes = linha.split()
        chave = partes[0].upper()

        # Identifica em qual secao do arquivo
        # estamos e armazena o numero de pontos linhas e cell_data declaradosw 
        if chave == "POINTS":
            # se tiver um segundo valor na linha tenta converter para int, se nao tiver deixa como None
            num_pontos_declarado = int(partes[1]) if len(partes) > 1 else None
            secao = "POINTS"
        elif chave == "LINES":
            num_linhas_declarado = int(partes[1]) if len(partes) > 1 else None
            secao = "LINES"
        elif chave == "CELL_DATA":
            num_cell_data_declarado = int(partes[1]) if len(partes) > 1 else None
            secao = "CELL_DATA"
        # ignora as linhas que comecam com esses nomes de chave
        elif chave in ("ASCII", "DATASET", "POINT_DATA", "SCALARS", "LOOKUP_TABLE"):
            continue

        # Leitura dos dados numericos de acordo com a secao atual
        elif secao == "POINTS":
            # adiciona as coordenadas convertidas para float na lista
            coordenadas.extend(float(valor) for valor in partes) 

        elif secao == "LINES":
            # tenta converter os valores para int, se nao conseguir adiciona a linha na lista de linhas ruins
            try:
                # converte os valores pra int e poe na lista
                valores = [int(valor) for valor in partes]
                # verifica se a linha tem os 3 valores (qtd_vertices, u, v), se nao adiciona a linha na lista de linhas ruins
                if len(valores) == 3:
                    linhas_lidas.append((valores[0], valores[1], valores[2]))
                else:
                    linhas_ruins.append(linha)
            except ValueError:
                linhas_ruins.append(linha)

        elif secao == "CELL_DATA":
            raios.extend(float(valor) for valor in partes)

    # Monta a lista de pontos V agrupando as coordenadas de 3 em 3 x, y, z
    # cada ponto e representado por um dicionario
    # cada ponto tem um id, coordenadas x, y, z e uma tupla com as coordenadas
    pontos: list[dict[str, Any]] = []
    # percorre a lista de coordenadas de 3 em 3 para criar os pontos
    for i in range(len(coordenadas) // 3):
        x, y, z = coordenadas[i * 3 : i * 3 + 3]
        pontos.append({"id": i, "x": x, "y": y, "z": z, "coord": (x, y, z)})

    # Monta a lista de segmentos E associando cada linha (u, v) ao seu respectivo raio
    segmentos: list[dict[str, Any]] = []
    for i, (qtd_vertices, u, v) in enumerate(linhas_lidas):
        raio = raios[i] if i < len(raios) else None
        segmentos.append(
            {
                "id": i,
                "u": u,
                "v": v,
                "extremos": (u, v),
                "qtd_vertices_registro": qtd_vertices,
                "raio": raio,
            }
        )

    # retorna um dicionario com todas as informacoes lidas do arquivo vtk
    return {
        "arquivo": Path(nome_arquivo).name,
        "codigo_modelo": transformar_nome_do_arquivo(nome_arquivo),
        "cabecalho": {
            "num_pontos_declarado": num_pontos_declarado,
            "num_linhas_declarado": num_linhas_declarado,
            "num_cell_data_declarado": num_cell_data_declarado,
            "sobra_floats_pontos": len(coordenadas) % 3,
            "linhas_malformadas": linhas_ruins,
        },
        "pontos": pontos,
        "segmentos": segmentos,
        "raios": raios,
    }


# Requisito A1 - faz a leitura de um arquivo .vtk no formato ASCII
# a partir do seu caminho relativo no disco e retorna um dicionario
def ler_arquivo_vtk(caminho_arquivo: str | Path) -> dict[str, Any]:
    """
    Requisito A1: Lê um arquivo .vtk a partir do seu caminho relativo no disco.
    """
    caminho = Path(caminho_arquivo)
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo VTK não encontrado: {caminho}")

    conteudo = caminho.read_text(encoding="utf-8", errors="replace")
    dados = ler_conteudo_vtk(conteudo, nome_arquivo=caminho.name)
    dados["caminho_arquivo"] = str(caminho)
    return dados
