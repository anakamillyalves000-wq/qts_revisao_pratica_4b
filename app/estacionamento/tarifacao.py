def calcular_tarifa_estacionamento(horas: int, perfil_usuario: str = "visitante") -> float: 

 if horas <= 0:
    return 0.0
 if horas <= 4:
   return round(4.0 * horas, 2)
 return round ((2.50 * horas) + 6.00, 2)