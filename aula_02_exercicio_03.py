# Constantes
DIAMETRO_MINIMO = 49.8
DIAMETRO_MAXIMO = 50.2
MASSA_MINIMA = 1.9
MASSA_MAXIMA = 2.1
TEMPERATURA_MAXIMA = 40
# Valores
diametro = float(input("Qual é o diametro da sua peça em mm? "))
massa = float(input("Qual é a massa da peça em Kg? "))
temperatura = float(input("Qual é a temperatura em °C? "))
# Aprovações
diametro_aprovado = DIAMETRO_MINIMO <= diametro <= DIAMETRO_MAXIMO
massa_aprovada = MASSA_MINIMA <= massa <= MASSA_MAXIMA
temperatura_aprovada = not (temperatura > TEMPERATURA_MAXIMA)
peca_aprovada = temperatura_aprovada and massa_aprovada and diametro_aprovado
peca_reprovada = not (temperatura_aprovada and massa_aprovada and diametro_aprovado)
# Resultado 
print(f"O diametro foi aprovado? {diametro_aprovado}")
print(f"A massa foi aprovada? {massa_aprovada}")
print(f"A temperatura foi aprovada? {temperatura_aprovada}")
print(f"A peça foi aprovada? {peca_aprovada}")
print(f"A peça foi reprovada? {peca_reprovada}")