# Força aplicada no objeto
forca = float(input("Qual a força sendo aplicada na superfície em Neutons? "))
# Área da placa
area = float(input("Qual a área da placa em metros quadrados? "))
# Pressão em pascal
pressao = forca / area
# Pressão em kilo pascal
pressao_kilopascal = pressao / 1000
# Resultado
print(f"A pressão em Pascal é {pressao:.2f} e em Kilo Pascal é {pressao_kilopascal:.2f}")