# Temperatura em Celsius
temperatura_celsius = float(input("Qual a temperatura do ambiente em Celsius?"))
# Temperatura em Fahrenheit
temperatura_fahrenheit = temperatura_celsius * 9/5 + 32
# Temperatura em Kelvin
temperatura_kelvin = temperatura_celsius + 273.15
# Resultados
print(f"A temperatura em Fahrenheit é {temperatura_fahrenheit:.2f}°F, em Kelvin é {temperatura_kelvin:.2f}K e em Celsius é {temperatura_celsius:.2f} °C")