"""Procesamiento de datos CSV de ventas por categoría."""
from collections import defaultdict


texto = input("Pega las líneas CSV (fecha,producto,categoria,monto), separadas por ;: ").strip()
lineas = [linea.strip() for linea in texto.split(";") if linea.strip()]
totales = defaultdict(float)
errores = 0

for numero, linea in enumerate(lineas, start=1):
    partes = [parte.strip() for parte in linea.split(",")]
    if len(partes) != 4:
        print(f"Línea {numero} inválida: se esperan 4 campos.")
        errores += 1
        continue
    try:
        monto = float(partes[3])
        if monto < 0:
            raise ValueError
    except ValueError:
        print(f"Línea {numero} inválida: monto no numérico o negativo.")
        errores += 1
        continue
    totales[partes[2]] += monto

print("\nVentas consolidadas por categoría:")
for categoria, total in sorted(totales.items()):
    print(f"{categoria}: ${total:,.2f}")
if totales:
    categoria_mayor = max(totales, key=totales.get)
    print(f"Mayor volumen de ingresos: {categoria_mayor} (${totales[categoria_mayor]:,.2f})")
else:
    print("No hay ventas válidas para consolidar.")
if errores:
    print(f"Líneas con errores: {errores}")
