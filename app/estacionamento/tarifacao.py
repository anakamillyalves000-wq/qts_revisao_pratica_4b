LIMITE_HORAS_CURTA = 4
VALOR_HORA_CURTA = 4.00
VALOR_HORA_LONGA = 2.50
TAXA_CONSERVACAO = 6.00


def calcular_tarifa_estacionamento(horas: float) -> float:
    if horas <= 0:
        return 0.0

    if horas <= LIMITE_HORAS_CURTA:
        valor = VALOR_HORA_CURTA * horas
    else:
        valor = (VALOR_HORA_LONGA * horas) + TAXA_CONSERVACAO

    return round(valor, 2)