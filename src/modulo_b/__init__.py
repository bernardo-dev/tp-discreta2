# Pacote do Modulo B - Teoria dos Numeros Aplicada a Consulta dos Segmentos
# Feito por Bernardo Sant' Anna Costa

from __future__ import annotations

# reexporta as funcoes e constantes das Partes B0 e B1 para facilitar os imports externos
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
    CONGRUENCIA_PADRAO_M1,
    CONGRUENCIA_PADRAO_M2,
    CONGRUENCIA_PADRAO_R1,
    CONGRUENCIA_PADRAO_R2,
    MODELOS_OBRIGATORIOS_B1,
    algoritmo_euclides,
    algoritmo_euclides_estendido,
    calcular_inverso_modular,
    consultar_segmentos_trilha1,
    gerar_discussao_critica_b1,
    processar_parte_b1_modelos,
    resolver_teorema_chines_resto,
)
from .modulo_b_numeros import (
    exportar_classes_modulares_csv,
    exportar_resumo_b1_csv,
    exportar_segmentos_b1_csv,
    formatar_resumo_b0,
    formatar_resumo_b1,
    processar_parte_b0_modelo,
    processar_parte_b0_segmentos,
)

# lista publica dos nomes exportados pelo pacote modulo_b
__all__ = [
    "CONGRUENCIA_PADRAO_M1",
    "CONGRUENCIA_PADRAO_M2",
    "CONGRUENCIA_PADRAO_R1",
    "CONGRUENCIA_PADRAO_R2",
    "MODELOS_OBRIGATORIOS_B1",
    "agrupar_segmentos_por_modulo",
    "algoritmo_euclides",
    "algoritmo_euclides_estendido",
    "analisar_principio_casa_dos_pombos",
    "calcular_inverso_modular",
    "calcular_medias_geometricas_classe",
    "consultar_por_residuo",
    "consultar_segmentos_trilha1",
    "exportar_classes_modulares_csv",
    "exportar_resumo_b1_csv",
    "exportar_segmentos_b1_csv",
    "formatar_resumo_b0",
    "formatar_resumo_b1",
    "gerar_discussao_critica_b04",
    "gerar_discussao_critica_b1",
    "processar_parte_b0_modelo",
    "processar_parte_b0_segmentos",
    "processar_parte_b1_modelos",
    "resolver_teorema_chines_resto",
    "validar_particao_modular",
]
