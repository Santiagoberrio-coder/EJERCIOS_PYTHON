"""Generador del triángulo de Pascal."""


while True:
    try:
        filas = int(input("Número de filas: "))
        if filas > 0:
            break
        print("El número de filas debe ser positivo.")
    except ValueError:
        print("Ingresa un número entero.")

triangulo = []
for i in range(filas):
    fila = [1] * (i + 1)
    if i >= 2:
        for j in range(1, i):
            fila[j] = triangulo[i - 1][j - 1] + triangulo[i - 1][j]
    triangulo.append(fila)

ancho_mayor = len(" ".join(str(valor) for valor in triangulo[-1]))
for fila in triangulo:
    linea = " ".join(str(valor) for valor in fila)
    print(linea.center(ancho_mayor))
