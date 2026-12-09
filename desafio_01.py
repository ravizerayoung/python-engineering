from math import pi
# Rotações por minuto
rotacoes_por_minuto = float(input("Quantas rotações por minuto acontecem? "))
# Torque
torque = float(input("Qual é o torque da máquina? "))
# Velocidade Angular
velocidade_angular = (2 * pi * rotacoes_por_minuto) / 60
# Potência em Watts
potencia_em_watts = torque * velocidade_angular
# Potencia em quilowatts
potencia_em_quilowatts = potencia_em_watts / 1000
# Resultados
print(f"A velocidade angular é {velocidade_angular:.2f}rad/s, a potencia em watts é {potencia_em_watts:.2f}W e em quilowatts é {potencia_em_quilowatts:.2f}kW")