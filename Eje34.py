"""Tabla de multiplicar tabulada."""


while True:
    try:
        numero = int(input("Ingresa un número entre 1 y 12: "))
        if 1 <= numero <= 12:
            break
        print("El número debe estar entre 1 y 12.")
    except ValueError:
        print("Ingresa un número entero.")

for i in range(1, 13):
    print(f"{numero:2d} x {i:2d} = {numero * i:3d}")
