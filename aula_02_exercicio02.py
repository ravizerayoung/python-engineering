# Constantes
TEMPERATURA_MAXIMA = 90
ROTACAO_MAXIMA = 3000
# Variaveis
temperatura = float(input("Qual é a temperatura do motor em graus °C? "))
rotacao = float(input("Qual é a rotação do motor em RPM? "))
# Comparação
superaquecimento = temperatura > TEMPERATURA_MAXIMA
excesso_rotacao = rotacao > ROTACAO_MAXIMA
# Operação
operacao_segura = not superaquecimento and not excesso_rotacao
alarme = superaquecimento or excesso_rotacao
# Resultado
print(f"A operação é segura? {operacao_segura}")
print(f"O alarme deve ser tocado? {alarme}")