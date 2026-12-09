# Massa em Kilogramas
massa = float(input("Digite a massa do objeto em Kg "))
# Velocidade em m/s
velocidade = float(input("Digite a velocidade do objeto em m/s "))
# Energia Cinética em Joules
energia_cinetica = (massa * velocidade ** 2) / 2
print(f"A energia cinetica do objeto é {energia_cinetica:.2f} J")