PRAZO_TOLERANCIA = 9
TARIFA_INICIAL = 3.52
TARIFA_ESTENDIDA = 5.00
ENCARGO_FIXO = 7.00

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0
    elif dias_atraso <= PRAZO_TOLERANCIA:
        valor = dias_atraso * TARIFA_INICIAL
    else:
        valor = (dias_atraso * TARIFA_INICIAL) + TARIFA_ESTENDIDA

        perfil_leitor = perfil_leitor.strip().lower()

    if perfil_leitor == "aluno":
        valor = valor * 0.50
    elif perfil_leitor == "funcionario":
        valor = valor * 0.20

    valor = min(valor, 60.00)

    return round(valor, 2)
