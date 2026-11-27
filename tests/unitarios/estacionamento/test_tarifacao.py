from app.estacionamento.tarifacao import calcular_tarifa_estacionamento

def test_tolerancia_de_saida_ou_entrada_nula():
    # Testes com valor zero ou negativo resulta em 0
    assert calcular_tarifa_estacionamento(0) == 0.0 
    assert calcular_tarifa_estacionamento (-1) == 0.0

def test_permanencia_curta():
    # Teste com permanência curta de 1 a 4 horas
    assert calcular_tarifa_estacionamento(3) == 12.0
    assert calcular_tarifa_estacionamento (2) == 8.0

def test_permanencia_prolongada():
    # Teste com permanência acima de 4 horas
    assert calcular_tarifa_estacionamento (6) == 21.0
    assert calcular_tarifa_estacionamento (7) == 23.5
    
def test_desconto_50_por_cento_para_aluno():
    # Teste com desconto de 50 % para alunos
    assert calcular_tarifa_estacionamento (2, "aluno") == 4.0
    assert calcular_tarifa_estacionamento (2, "ALUNO") == 4.0
    assert calcular_tarifa_estacionamento (2, " ALUNO ") == 4.0
    assert calcular_tarifa_estacionamento (2, " aluno ") == 4.0
    
def test_desconto_30_por_cento_para_professor():
    # Teste com desconto de 30% para professores
    assert calcular_tarifa_estacionamento (3, "professor")  == 8.4
    assert calcular_tarifa_estacionamento (3, " professor ")  == 8.4
    assert calcular_tarifa_estacionamento (3, "PROFESSOR")  == 8.4
    assert calcular_tarifa_estacionamento (3, " PROFESSOR ")  == 8.4
    
def test_sem_desconto_para_perfis_desconhecidos():
    # Teste com perfis desconhecidos/Visitante
    assert calcular_tarifa_estacionamento (3, "visitante") == 12.0
    assert calcular_tarifa_estacionamento (3, " Visitante ") == 12.0
    assert calcular_tarifa_estacionamento (3, "desconhecido") == 12.0
    assert calcular_tarifa_estacionamento (3, " Desconhecido ") == 12.0
    
def test_teto_de_50_reais_em_estadias_prolongadas():
    assert calcular_tarifa_estacionamento (24, "visitante") == 50.0 