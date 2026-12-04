"""Conversor de pesos colombianos a divisas con tasas de referencia editables."""


tasas = {
    "USD": 4000.0,  # COP por USD
    "EUR": 4300.0,  # COP por EUR
    "JPY": 27.0,    # COP por JPY
}

while True:
    try:
        cop = float(input("Cantidad en pesos colombianos (COP): $"))
        if cop >= 0:
            break
        print("La cantidad no puede ser negativa.")
    except ValueError:
        print("Ingresa un número válido.")

equivalencias = {divisa: cop / tasa for divisa, tasa in tasas.items()}
print("\nEquivalencias aproximadas:")
print(f"  USD: US${equivalencias['USD']:.2f}")
print(f"  EUR: €{equivalencias['EUR']:.2f}")
print(f"  JPY: ¥{equivalencias['JPY']:.2f}")
print("\n1. USD   2. EUR   3. JPY")
opcion = input("Selecciona la divisa que deseas consultar: ").strip()
seleccion = {"1": "USD", "2": "EUR", "3": "JPY"}
if opcion in seleccion:
    divisa = seleccion[opcion]
    simbolo = {"USD": "US$", "EUR": "€", "JPY": "¥"}[divisa]
    print(f"Conversión seleccionada: {simbolo}{equivalencias[divisa]:.2f}")
else:
    print("Opción no válida; se mostraron las tres equivalencias.")
