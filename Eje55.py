"""Varianza poblacional y muestral con desviación muestral."""
import math


while True:
    try:
        cantidad = int(input("Cantidad de datos: "))
        if cantidad > 0:
            break
        print("La cantidad debe ser positiva.")
    except ValueError:
        print("Ingresa un número entero.")

datos = []
for i in range(cantidad):
    while True:
        try:
            datos.append(float(input(f"Dato {i + 1}: ")))
            break
        except ValueError:
            print("Ingresa un número válido.")

media = sum(datos) / cantidad
sumatoria_cuadratica = sum((dato - media) ** 2 for dato in datos)
varianza_poblacional = sumatoria_cuadratica / cantidad
varianza_muestral = sumatoria_cuadratica / (cantidad - 1) if cantidad > 1 else 0
desviacion_muestral = math.sqrt(varianza_muestral)
print(f"Media: {media:.6f}")
print(f"Varianza poblacional: {varianza_poblacional:.6f}")
print(f"Varianza muestral: {varianza_muestral:.6f}")
print(f"Desviación estándar muestral: {desviacion_muestral:.6f}")
