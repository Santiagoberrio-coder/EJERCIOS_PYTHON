"""Ordenamiento Selection Sort de 20 enteros con seguimiento de intercambios."""


numeros = []
for indice in range(20):
    while True:
        try:
            numeros.append(int(input(f"Número {indice + 1}/20: ")))
            break
        except ValueError:
            print("Ingresa un número entero.")

print("\nLista inicial:", numeros)
for i in range(len(numeros) - 1):
    indice_minimo = i
    for j in range(i + 1, len(numeros)):
        if numeros[j] < numeros[indice_minimo]:
            indice_minimo = j
    if indice_minimo != i:
        numeros[i], numeros[indice_minimo] = numeros[indice_minimo], numeros[i]
        print(f"Intercambio en posición {i}: {numeros}")

print("\nLista ordenada:", numeros)
