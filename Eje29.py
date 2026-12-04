"""Descomposición en factores primos."""


while True:
    try:
        numero_original = int(input("Ingresa un entero mayor que 1: "))
        if numero_original > 1:
            break
        print("El número debe ser mayor que 1.")
    except ValueError:
        print("Ingresa un número entero.")

numero = numero_original
factores = []
divisor = 2
while divisor * divisor <= numero:
    while numero % divisor == 0:
        factores.append(divisor)
        numero //= divisor
    divisor += 1
if numero > 1:
    factores.append(numero)

print(f"{numero_original} = {' x '.join(str(factor) for factor in factores)}")
