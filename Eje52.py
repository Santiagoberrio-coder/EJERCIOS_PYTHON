"""Criba de Eratóstenes."""
import math


while True:
    try:
        limite = int(input("Ingresa el límite N: "))
        if limite >= 0:
            break
        print("N no puede ser negativo.")
    except ValueError:
        print("Ingresa un número entero.")

primos = [True] * (limite + 1)
if limite >= 0:
    primos[0] = False
if limite >= 1:
    primos[1] = False

for p in range(2, int(math.sqrt(limite)) + 1):
    if primos[p]:
        for multiplo in range(p * p, limite + 1, p):
            primos[multiplo] = False

resultado = [numero for numero in range(limite + 1) if primos[numero]]
print("Primos encontrados:", resultado)
print(f"Cantidad: {len(resultado)}")
