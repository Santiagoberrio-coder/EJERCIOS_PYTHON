"""Distancias euclidiana y Manhattan entre dos puntos."""
import math


def leer_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingresa un número válido.")


x1 = leer_numero("Coordenada x1: ")
y1 = leer_numero("Coordenada y1: ")
x2 = leer_numero("Coordenada x2: ")
y2 = leer_numero("Coordenada y2: ")

euclidiana = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
manhattan = abs(x2 - x1) + abs(y2 - y1)
print(f"Distancia euclidiana: {euclidiana:.2f}")
print(f"Distancia Manhattan: {manhattan:.2f}")
