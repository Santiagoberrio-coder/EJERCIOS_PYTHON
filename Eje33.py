"""Sistema POS con catálogo y carrito."""


catalogo = {
    "A001": {"nombre": "Arroz", "precio": 3500},
    "A002": {"nombre": "Leche", "precio": 4200},
    "A003": {"nombre": "Café", "precio": 18000},
}
carrito = {}

while True:
    print("\n1. Agregar  2. Eliminar  3. Ver recibo  4. Finalizar")
    opcion = input("Opción: ").strip()
    if opcion == "1":
        print("Catálogo:", ", ".join(f"{codigo}: {dato['nombre']} (${dato['precio']:,.0f})"
                                   for codigo, dato in catalogo.items()))
        codigo = input("Código: ").strip().upper()
        if codigo not in catalogo:
            print("Código no válido.")
            continue
        try:
            cantidad = int(input("Cantidad: "))
            if cantidad <= 0:
                print("La cantidad debe ser positiva.")
                continue
        except ValueError:
            print("Ingresa una cantidad entera.")
            continue
        if codigo in carrito:
            carrito[codigo]["cantidad"] += cantidad
        else:
            carrito[codigo] = {"cantidad": cantidad, "producto": catalogo[codigo]}
    elif opcion == "2":
        codigo = input("Código a eliminar: ").strip().upper()
        if codigo in carrito:
            del carrito[codigo]
            print("Ítem eliminado.")
        else:
            print("El ítem no está en el carrito.")
    elif opcion == "3":
        subtotal = sum(
            dato["cantidad"] * dato["producto"]["precio"]
            for dato in carrito.values()
        )
        print(f"Subtotal actual: ${subtotal:,.2f}")
    elif opcion == "4":
        break
    else:
        print("Opción no válida.")

subtotal = sum(dato["cantidad"] * dato["producto"]["precio"] for dato in carrito.values())
iva = subtotal * 0.19
total = subtotal + iva
print("\nRECIBO")
for codigo, dato in carrito.items():
    nombre = dato["producto"]["nombre"]
    precio = dato["producto"]["precio"]
    print(f"{codigo} {nombre:<15} x{dato['cantidad']}  ${dato['cantidad'] * precio:,.2f}")
print(f"Subtotal: ${subtotal:,.2f}")
print(f"IVA 19%:  ${iva:,.2f}")
print(f"Total:    ${total:,.2f}")
