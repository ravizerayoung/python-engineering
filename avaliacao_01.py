# Grandezas Físicas que serão usadas nos calculos
massa_do_veiculo = float(input("Quantos kilogramas o veículo pesa? "))
velocidade_inicial = float(input("Qual a velocidade inical do carro? "))
velocidade_final = float(input("Qual a velocidade final do carro? "))
tempo_de_aceleracao = float(input("Qual foi o tempo que ele acelerou? "))
# Formulas
# Aceleração
aceleracao = (velocidade_final - velocidade_inicial) / tempo_de_aceleracao
# Força resultante
forca = massa_do_veiculo * aceleracao
# Energia cinética inicial
energia_cinetica_inicial = (massa_do_veiculo * velocidade_inicial ** 2) / 2
# Energia cinética final
energia_cinetica_final = (massa_do_veiculo * velocidade_final ** 2) / 2
# Potência resultante média
potencia_resultante_media = (energia_cinetica_final - energia_cinetica_inicial) / tempo_de_aceleracao
print(f"A aceleração do Veículo é {aceleracao:.2f}m/s²")
print(f"A força resultante é {forca:.2f}N")
print(f"A energia cinetica inicial e final são respectivamente {energia_cinetica_inicial:.2f}J e {energia_cinetica_final:.2f}J")
print(f"e por fim a potencia resultante média é {potencia_resultante_media:.2f}W")