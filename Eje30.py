"""Controlador de semáforo por flujo vehicular."""


def leer_no_negativo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            print("El número de vehículos no puede ser negativo.")
        except ValueError:
            print("Ingresa un número entero.")


principal = leer_no_negativo("Vehículos en la vía principal: ")
secundaria = leer_no_negativo("Vehículos en la vía secundaria: ")

if abs(principal - secundaria) < 5:
    verde_principal, verde_secundaria = 30, 30
elif principal >= 2 * secundaria:
    verde_principal, verde_secundaria = 60, 15
else:
    verde_principal = 30
    verde_secundaria = 30

print(f"Luz verde vía principal: {verde_principal} segundos")
print(f"Luz verde vía secundaria: {verde_secundaria} segundos")
