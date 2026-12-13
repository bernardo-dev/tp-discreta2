# CCO Explorer

Este repositório contém o trabalho prático da disciplina **BCC102 — Matemática
Discreta II**, do período 2026.2, do Departamento de Computação da Universidade
Federal de Ouro Preto (UFOP).

O **CCO Explorer** analisa modelos tridimensionais de árvores vasculares geradas
pelo método CCO, representando seus pontos e segmentos com conceitos de
Matemática Discreta e produzindo validações, geometria 3D e visualizações
reproduzíveis. A referência completa do trabalho é o arquivo
[`CCO_Explorer_TP_Matematica_Discreta_II-v2.pdf`](CCO_Explorer_TP_Matematica_Discreta_II-v2.pdf).

> **Interface gráfica online (sem instalação):** a aplicação interativa também
> pode ser acessada diretamente pelo navegador, sem precisar instalar as
> dependências do Python ou compilar o projeto localmente, através do URL público
> disponível em
> [https://bernardo-dev-tp-discreta2.streamlit.app](https://bernardo-dev-tp-discreta2.streamlit.app).

Os dados fornecidos estão em `data/dados_modelos3D/`. Cada modelo é um arquivo
VTK com seis variantes de Nterm (16, 32, 64, 128, 256 e 512). Os arquivos PNG
incluídos são apenas ilustrativos; os resultados devem ser calculados a partir
dos VTK.

## Estrutura do projeto

- `src/modulo_a/`: núcleo do Módulo A (leitura VTK, geometria 3D, validação e
  identificação estrutural).
- `src/modulo_a/modulo_a_vtk.py`: interface de linha de comando do Módulo A.
- `src/modulo_b/`: núcleo do Módulo B — Teoria dos Números (Parte B0: classes
  de resíduos mod 7, validação da partição, Casa dos Pombos e consulta; Parte B1,
  **Trilha 1 escolhida**: Algoritmo de Euclides e Teorema Chinês do Resto).
- `src/modulo_b/modulo_b_numeros.py`: interface de linha de comando do Módulo B
  (Partes B0 e B1 — Trilha 1).
- `src/modulo_c/`: núcleo do Módulo C (técnicas de contagem, inclusão–exclusão e
  recorrências).
- `src/modulo_d/`: núcleo do Módulo D (relação pai–filho, matriz de adjacência,
  propriedades, função pai, fecho transitivo, ordem parcial e equivalência modular).
- `src/interface/`: módulos e abas da interface gráfica divididos por módulo
  (`modulo_a/`, `modulo_b/`, `modulo_c/`, `modulo_d/` e `modulo_e/`).
- `app.py`: ponto de entrada principal da interface gráfica interativa com
  Streamlit e Plotly.
- `data/dados_modelos3D/`: modelos VTK e imagens PNG fornecidos.
- `resultados/`: arquivos CSV gerados pelo programa.
- `tests/`: testes automatizados com pytest.
- `requirements.txt`: dependências Python do projeto.

## Trilha Eletiva B1 Escolhida

Conforme exigido na Seção 5.2 e na Seção 9 do enunciado, este projeto adota a
**Trilha 1 — Algoritmo de Euclides e Teorema Chinês do Resto (recomendada)**:

- Verificação de $\mathrm{mdc}(4, 5) = 1$ pelo Algoritmo de Euclides (e
  Identidade de Bézout pelo Algoritmo Estendido);
- Resolução do sistema simultâneo $i \equiv 1 \pmod 4$ e $i \equiv 2 \pmod 5$
  pelo Teorema Chinês do Resto, obtendo a classe equivalente $i \equiv 17 \pmod{20}$;
- Seleção cruzada direta pelas duas congruências e pela congruência equivalente
  sobre `tree3D_Nterm128.vtk` (12 segmentos) e `tree3D_Nterm512.vtk` (51 segmentos),
  informando quantidade, comprimento 3D médio, raio médio e a discussão crítica
  sobre os limites computacionais dos identificadores.

## Requisitos

- Python 3.
- Terminal ou prompt de comandos.
- Os modelos VTK encontrados em `data/dados_modelos3D/`.

Não é necessário instalar bibliotecas adicionais para executar o núcleo do
Módulo A pela linha de comando. Os dados são processados com recursos padrão
do Python.

Para utilizar apenas a interface gráfica interativa sem instalar Python nem
dependências localmente, basta acessar o URL público
[https://bernardo-dev-tp-discreta2.streamlit.app](https://bernardo-dev-tp-discreta2.streamlit.app)
diretamente pelo navegador.

## Executar apenas pela linha de comando

Execute os comandos a partir da raiz deste repositório.

No Windows (Prompt de Comando ou PowerShell):

```powershell
python src\modulo_a\modulo_a_vtk.py
```

No Linux ou macOS:

```bash
python3 src/modulo_a/modulo_a_vtk.py
```

O comando padrão:

1. processa os seis modelos VTK;
2. gera `resultados/tabela_consolidada_6_modelos.csv`;
3. processa `tree3D_Nterm016.vtk`;
4. gera `resultados/segmentos_Nterm016.csv`;
5. imprime o resumo matemático no terminal.

É possível informar outra pasta de entrada, modelo e pasta de saída:

```powershell
python src\modulo_a\modulo_a_vtk.py --entrada data\dados_modelos3D --modelo tree3D_Nterm128.vtk --saida resultados
```

```bash
python3 src/modulo_a/modulo_a_vtk.py --entrada data/dados_modelos3D --modelo tree3D_Nterm128.vtk --saida resultados
```

Para consultar todas as opções do Módulo A:

```powershell
python src\modulo_a\modulo_a_vtk.py --help
```

Para executar o **Módulo B (Parte B0 + Parte B1 — Trilha 1 TCR)** pela linha de comando:

```powershell
python src\modulo_b\modulo_b_numeros.py --entrada data\dados_modelos3D --modelo tree3D_Nterm128.vtk --trilha crt --saida resultados
```

```bash
python3 src/modulo_b/modulo_b_numeros.py --entrada data/dados_modelos3D --modelo tree3D_Nterm128.vtk --trilha crt --saida resultados
```

Os parâmetros `--entrada`, `--modelo`, `--trilha` e `--saida` usam caminhos
relativos ao diretório atual. Assim, o programa não depende de caminhos
absolutos específicos do computador.

## Executar os testes pela linha de comando

Após instalar as dependências do arquivo `requirements.txt`, os testes podem
ser executados com:

```powershell
python -m pytest tests
```

## Interface gráfica com Streamlit

A interface gráfica permite selecionar os modelos VTK, consultar pontos e
segmentos, visualizar a árvore vascular em 3D e exportar os dados processados.

### Acesso direto pela web (sem instalação)

A interface gráfica também pode ser acessada diretamente pelo navegador, **sem
precisar instalar as dependências do Python e sem precisar compilar ou executar
o projeto localmente**, através do URL público disponível em:

- **Interface gráfica online:** [https://bernardo-dev-tp-discreta2.streamlit.app](https://bernardo-dev-tp-discreta2.streamlit.app)

### Execução local (ambiente virtual)

Caso deseje executar a interface gráfica localmente em sua máquina, recomenda-se
utilizar um ambiente virtual para isolar as dependências.

#### 1. Criar o ambiente virtual

Na raiz do repositório, no Windows:

```powershell
python -m venv .venv
```

No Linux ou macOS:

```bash
python3 -m venv .venv
```

#### 2. Ativar o ambiente virtual

Windows — Prompt de Comando:

```bat
.venv\Scripts\activate.bat
```

Windows — PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

#### 3. Instalar as dependências

Com o ambiente virtual ativado, atualize o `pip` e instale todos os pacotes de
`requirements.txt`:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

O arquivo `requirements.txt` inclui:

- `pandas` e `numpy`: manipulação e cálculo dos dados;
- `plotly`: renderização interativa do modelo 3D;
- `streamlit`: interface gráfica;
- `pytest`: testes automatizados.

#### 4. Executar a interface gráfica

Ainda na raiz do repositório:

```powershell
python -m streamlit run app.py
```

Ou, usando o executável do ambiente ativo:

```powershell
streamlit run app.py
```

O Streamlit exibirá um endereço local, normalmente `http://localhost:8501`.
Abra esse endereço no navegador. Para encerrar o servidor, pressione `Ctrl+C`
no terminal.

#### 5. Desativar o ambiente virtual

Quando terminar:

```powershell
deactivate
```

## Resultados gerados

Os resultados tabulares ficam em `resultados/`. O programa gera, entre outros:

- `tabela_consolidada_6_modelos.csv`: resumo estrutural dos seis modelos (Módulo A);
- `segmentos_Nterm016.csv` / `segmentos_Nterm128.csv`: atributos 3D dos segmentos (Módulo A);
- `b0_classes_mod7_Nterm128.csv`: tabela das classes de congruência módulo 7 (Módulo B0);
- `b1_trilha1_tcr_resumo.csv`: resumo comparativo da Trilha 1 (Euclides e TCR) em `Nterm128` e `Nterm512` com quantidade selecionada, comprimento 3D médio e raio médio (Módulo B1);
- `b1_trilha1_segmentos_Nterm128.csv` e `b1_trilha1_segmentos_Nterm512.csv`: lista detalhada dos segmentos selecionados na classe $i \equiv 17 \pmod{20}$ com verificação das congruências e medidas geométricas (Módulo B1);
- `c11_*.csv` a `c2_recorrencias.csv` e `d1_*.csv` a `d6_*.csv`: resultados dos Módulos C e D.

Os valores exibidos são calculados a partir dos VTK nas unidades originais dos
arquivos. Os raios não são convertidos para metros ou milímetros, pois o
enunciado não define uma unidade física.