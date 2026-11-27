# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso
@pytest.mark.parametrize("dias_atraso, esperado", [
    (0, 0.0),
    (1, 3.52),
    (7, 24.64),
    (8, 28.16),
])
def test_calcular_multa_atraso_basica(dias_atraso, esperado):
    assert calcular_multa_atraso(dias_atraso) == esperado