"""Búsqueda binaria con trazabilidad de subrangos."""


numeros = list(range(0, 200, 2))
while True:
    try:
        clave = int(input("Ingresa el valor entero a buscar: "))
        break
    except ValueError:
        print("Ingresa un número entero.")

low = 0
high = len(numeros) - 1
comparaciones = 0
posicion = -1
while low <= high:
    comparaciones += 1
    mid = (low + high) // 2
    print(f"Comparación {comparaciones}: subrango [{low}, {high}], medio {mid} ({numeros[mid]})")
    if numeros[mid] == clave:
        posicion = mid
        break
    if numeros[mid] < clave:
        low = mid + 1
    else:
        high = mid - 1

if posicion >= 0:
    print(f"Elemento encontrado en la posición {posicion}.")
else:
    print("El elemento no está presente.")
print(f"Comparaciones binarias: {comparaciones}")
print(f"Comparaciones máximas aproximadas en búsqueda lineal: {len(numeros)}")
