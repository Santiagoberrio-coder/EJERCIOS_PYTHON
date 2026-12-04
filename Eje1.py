"""Simulador de facturación y descuentos dinámicos."""


def leer_float(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("El valor no puede ser negativo.")
                continue
            return valor
        except ValueError:
            print("Ingresa un número válido.")


subtotal = leer_float("Monto bruto de la compra: $")
cliente = input("Tipo de cliente (Regular, VIP o Corporativo): ").strip().lower()
while cliente not in {"regular", "vip", "corporativo"}:
    cliente = input("Tipo no válido. Ingresa Regular, VIP o Corporativo: ").strip().lower()
while True:
    try:
        articulos = int(input("Cantidad de artículos: "))
        if articulos >= 0:
            break
        print("La cantidad no puede ser negativa.")
    except ValueError:
        print("Ingresa una cantidad entera.")

descuento_pct = 0
if cliente == "vip" and subtotal > 500_000:
    descuento_pct = 15
elif cliente == "corporativo":
    descuento_pct = 10 + (5 if articulos > 20 else 0)
elif cliente == "regular" and subtotal > 300_000:
    descuento_pct = 5

descuento = subtotal * descuento_pct / 100
base_iva = subtotal - descuento
iva = base_iva * 0.19
total = base_iva + iva

print(f"\nSubtotal:       ${subtotal:,.2f}")
print(f"Descuento ({descuento_pct}%): ${descuento:,.2f}")
print(f"Base para IVA:  ${base_iva:,.2f}")
print(f"IVA (19%):      ${iva:,.2f}")
print(f"Total final:    ${total:,.2f}")
