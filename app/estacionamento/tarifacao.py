LIMITE_HORAS_CURTA = 4
VALOR_HORA_CURTA = 4.00
VALOR_HORA_LONGA = 2.50
TAXA_CONSERVACAO = 6.00
TETO_TARIFA = 50.0


def calcular_tarifa_estacionamento(horas: float, perfil: str| None = None) -> float:
    # Se o valor escrito for 0 ou negativo retornará 0
    if horas <= 0:
        return 0.0

    if horas <= LIMITE_HORAS_CURTA: # Se as horas forem menor ou igual a 4
        valor = VALOR_HORA_CURTA * horas # Retorna esse valor, 4 * as horas
    else:
        valor = (VALOR_HORA_LONGA * horas) + TAXA_CONSERVACAO

    perfil_normalizado = perfil.strip().lower() if isinstance(perfil, str) else ""
    
    if perfil_normalizado == "aluno":
        valor = valor * 0.5
        
    elif perfil_normalizado == "professor":
        valor = valor * 0.7    
        
    valor = min(valor, TETO_TARIFA)    
    return round(valor,2)
    