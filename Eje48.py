"""Difusión térmica unidimensional de 10 nodos."""


temperaturas = [100.0] + [25.0] * 8 + [0.0]
while True:
    try:
        pasos = int(input("Cantidad de pasos de tiempo K: "))
        if pasos >= 0:
            break
        print("K no puede ser negativo.")
    except ValueError:
        print("Ingresa un número entero.")

print(f"Estado inicial: {[round(valor, 2) for valor in temperaturas]}")
for paso in range(pasos):
    nuevo = temperaturas.copy()
    for i in range(1, len(temperaturas) - 1):
        nuevo[i] = (temperaturas[i - 1] + temperaturas[i + 1]) / 2
    temperaturas = nuevo

print(f"Distribución final después de {pasos} pasos:")
print([round(valor, 2) for valor in temperaturas])
