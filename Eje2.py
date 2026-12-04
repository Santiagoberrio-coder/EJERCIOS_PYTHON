"""Detección de anomalías en 15 lecturas de temperatura."""
import math


lecturas = []
for indice in range(15):
    while True:
        try:
            lecturas.append(float(input(f"Lectura {indice + 1} (°C): ")))
            break
        except ValueError:
            print("Ingresa un número válido.")

promedio = sum(lecturas) / len(lecturas)
varianza = sum((valor - promedio) ** 2 for valor in lecturas) / len(lecturas)
desviacion = math.sqrt(varianza)
anomalias = []
if desviacion > 0:
    anomalias = [
        (indice + 1, valor)
        for indice, valor in enumerate(lecturas)
        if abs(valor - promedio) > 2.5 * desviacion
    ]

print(f"\nPromedio: {promedio:.2f} °C")
print(f"Desviación estándar poblacional: {desviacion:.2f} °C")
if anomalias:
    print("Lecturas anómalas (índice/instante, valor):")
    for indice, valor in anomalias:
        print(f"  {indice}: {valor:.2f} °C")
else:
    print("No se detectaron anomalías.")
if desviacion == 0:
    print("Todas las lecturas son idénticas; no hay desviaciones.")
