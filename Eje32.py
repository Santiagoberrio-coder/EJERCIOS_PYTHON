"""Verificador de cuadrado mágico 3 x 3."""


matriz = []
print("Ingresa una matriz de 3 x 3:")
for i in range(3):
    fila = []
    for j in range(3):
        while True:
            try:
                fila.append(int(input(f"Elemento [{i + 1}][{j + 1}]: ")))
                break
            except ValueError:
                print("Ingresa un número entero.")
    matriz.append(fila)

constante = sum(matriz[0])
filas_validas = all(sum(fila) == constante for fila in matriz)
columnas_validas = all(sum(matriz[i][j] for i in range(3)) == constante for j in range(3))
diagonal_principal = sum(matriz[i][i] for i in range(3))
diagonal_secundaria = sum(matriz[i][2 - i] for i in range(3))

print(f"Constante mágica: {constante}")
if filas_validas and columnas_validas and diagonal_principal == constante and diagonal_secundaria == constante:
    print("La matriz sí es un cuadrado mágico.")
else:
    print("La matriz no es un cuadrado mágico.")
