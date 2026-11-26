from app.estacionamento.tarifacao import calcular_tarifa_estacionamento

def test_tolerancia_de_saida_ou_entrada_nula():
    # Testes com valor zero ou negativo resulta em 0
    assert calcular_tarifa_estacionamento(0) == 0.0 
    assert calcular_tarifa_estacionamento (-1) == 0

def test_permanencia_curta():
    # Teste com permanência curta de 1 a 4 horas
    assert calcular_tarifa_estacionamento(3) == 12.0
    assert calcular_tarifa_estacionamento (2) == 8.0

def test_permanencia_prolongada():
    # Teste com permanência acima de 4 horas
    assert calcular_tarifa_estacionamento (6) == 21.0
    assert calcular_tarifa_estacionamento (7) == 23.5