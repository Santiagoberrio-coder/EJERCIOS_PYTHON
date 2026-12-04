"""Control básico de inventario y alerta de reabastecimiento."""


productos = {
    "P001": {"nombre": "Arroz", "existencia": 12, "minimo_requerido": 10, "costo_unitario": 3500},
    "P002": {"nombre": "Leche", "existencia": 5, "minimo_requerido": 8, "costo_unitario": 4200},
    "P003": {"nombre": "Café", "existencia": 3, "minimo_requerido": 6, "costo_unitario": 18000},
}

print("Inventario disponible:")
for codigo, producto in productos.items():
    print(f"{codigo}: {producto['nombre']} ({producto['existencia']} unidades)")
while input("\n¿Registrar una venta? (s/n): ").strip().lower() == "s":
    codigo = input("Código del producto: ").strip().upper()
    if codigo not in productos:
        print("Código no encontrado.")
        continue
    try:
        cantidad = int(input("Unidades vendidas: "))
        if cantidad <= 0 or cantidad > productos[codigo]["existencia"]:
            print("Cantidad inválida o superior a la existencia.")
            continue
    except ValueError:
        print("Ingresa una cantidad entera.")
        continue
    productos[codigo]["existencia"] -= cantidad
    print("Venta registrada.")

por_reponer = []
print("\nProductos por debajo del mínimo:")
for codigo, producto in productos.items():
    faltante = max(0, producto["minimo_requerido"] - producto["existencia"])
    if faltante:
        costo = faltante * producto["costo_unitario"]
        por_reponer.append((codigo, producto["nombre"], faltante, costo))
        print(f"{codigo} {producto['nombre']}: reponer {faltante}, costo estimado ${costo:,.2f}")
if not por_reponer:
    print("No hay productos por reabastecer.")
print(f"Valor total estimado de reabastecimiento: ${sum(item[3] for item in por_reponer):,.2f}")
