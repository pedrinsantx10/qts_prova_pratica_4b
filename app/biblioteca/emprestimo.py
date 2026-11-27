
PRAZO_TOLERANCIA = 9
TARIFA_INICIAL = 3.52
TARIFA_ESTENDIDA = 5.00
ENCARGO_FIXO = 7.00
TETO_MAXIMO_MULTA = 60.00

FATORES_PAGAMENTO_PERFIL = {
    "aluno": 1.0,
    "funcionario": 0.80,
    "professor": 0.50
}

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    perfil_leitor = perfil_leitor.strip().lower()

    if dias_atraso <= 0:
        return 0.0

    fator = FATORES_PAGAMENTO_PERFIL.get(perfil_leitor, 1.0)
    
    if dias_atraso <= PRAZO_TOLERANCIA:
        valor = dias_atraso * TARIFA_INICIAL
    else:
        valor = (dias_atraso * TARIFA_INICIAL) + TARIFA_ESTENDIDA

    valor = valor * fator
    valor = min(valor, TETO_MAXIMO_MULTA)

    return round(valor, 2)
