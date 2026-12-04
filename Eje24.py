"""Multiplicación manual de matrices bidimensionales."""


def leer_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("La dimensión debe ser mayor que cero.")
        except ValueError:
            print("Ingresa un número entero.")


def leer_matriz(nombre, filas, columnas):
    matriz = []
    print(f"\nIngresa los elementos de la matriz {nombre}:")
    for i in range(filas):
        fila = []
        for j in range(columnas):
            while True:
                try:
                    fila.append(float(input(f"{nombre}[{i + 1}][{j + 1}]: ")))
                    break
                except ValueError:
                    print("Ingresa un número válido.")
        matriz.append(fila)
    return matriz


filas_a = leer_entero_positivo("Filas de A (m): ")
columnas_a = leer_entero_positivo("Columnas de A (n): ")
filas_b = leer_entero_positivo("Filas de B (p): ")
columnas_b = leer_entero_positivo("Columnas de B (q): ")
if columnas_a != filas_b:
    print("No se pueden multiplicar: las columnas de A deben ser iguales a las filas de B.")
    raise SystemExit(1)

a = leer_matriz("A", filas_a, columnas_a)
b = leer_matriz("B", filas_b, columnas_b)
c = []
for i in range(filas_a):
    fila = []
    for j in range(columnas_b):
        suma = 0
        for k in range(columnas_a):
            suma += a[i][k] * b[k][j]
        fila.append(suma)
    c.append(fila)

print("\nMatriz resultante C = A x B:")
for fila in c:
    print(" ".join(f"{valor:10.2f}" for valor in fila))
