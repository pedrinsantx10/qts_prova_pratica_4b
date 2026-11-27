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
    (1, 1.76),
    (7, 12.32),
    (8, 14.08),
])
def test_calcular_multa_atraso_basica(dias_atraso, esperado):
    assert calcular_multa_atraso(dias_atraso) == esperado

@pytest.mark.parametrize("dias_atraso, perfil_leitor, esperado", [
    (2, "professor", 7.04),
    (8, "aluno", 14.08),
    (14, "funcionario", 10.86),
    (2, " Professor ", 7.04),
    (2, "ALUNO", 7.04),
    (2, "funcionario", 1.41),
    (8, "professor", 28.16),
    (24, "aluno", 44.74),
    (5, "funcionario", 3.52),
])
def test_calcular_multa_atraso_por_perfil(dias_atraso, perfil_leitor, esperado):
    assert calcular_multa_atraso(dias_atraso, perfil_leitor) == esperado