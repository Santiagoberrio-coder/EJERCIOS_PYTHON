"""Liquidación de multas por mora de préstamo de libro."""


while True:
    try:
        dias = int(input("Cantidad de días de mora: "))
        if dias >= 0:
            break
        print("Los días no pueden ser negativos.")
    except ValueError:
        print("Ingresa un número entero.")

if dias == 0:
    primeros = agravados = sancion = total = 0
else:
    primeros = min(dias, 5)
    agravados = max(0, min(dias - 5, 10))
    adicionales = max(0, dias - 15)
    sancion = 20000 if dias > 15 else 0
    if dias > 15:
        agravados = 10
    total = primeros * 2000 + agravados * 4000 + adicionales * 4000 + sancion

print(f"Días base (primeros 5): {primeros} x $2.000")
print(f"Días agravados del 6 al 15: {agravados} x $4.000")
print(f"Días adicionales al día 15: {max(0, dias - 15)} x $4.000")
print(f"Sanción administrativa: ${sancion:,.0f}")
print(f"Total de multa: ${total:,.0f}")
if dias > 15:
    print("Estado del usuario: SUSPENDIDO")
