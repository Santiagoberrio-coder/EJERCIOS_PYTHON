"""Reporte de asistencia y puntualidad para 10 empleados."""


empleados = []
for indice in range(10):
    nombre = input(f"Nombre del empleado {indice + 1}: ").strip()
    while not nombre:
        nombre = input("El nombre no puede estar vacío: ").strip()
    while True:
        try:
            llegada = int(input(f"Minutos transcurridos del día para {nombre}: "))
            if not 0 <= llegada < 1440:
                print("La hora debe estar entre 0 y 1439 minutos.")
                continue
            break
        except ValueError:
            print("Ingresa un número entero.")
    empleados.append((nombre, llegada))

retrasados = 0
retrasos_superiores = []
print("\nReporte:")
for nombre, llegada in empleados:
    retraso = max(0, llegada - 480)
    if llegada <= 480:
        estado = "A tiempo"
    elif llegada <= 490:
        estado = "Dentro de la tolerancia"
    else:
        estado = "Con retraso"
        retrasados += 1
    print(f"{nombre}: {llegada // 60:02d}:{llegada % 60:02d} — {estado}")
    if retraso > 15:
        retrasos_superiores.append((nombre, retraso))

porcentaje = retrasados / len(empleados) * 100
print(f"\nImpuntualidad (>490 min): {retrasados}/10 = {porcentaje:.1f}%")
print("Empleados con retraso superior a 15 minutos:")
if retrasos_superiores:
    for nombre, minutos in sorted(retrasos_superiores):
        print(f"  {nombre}: {minutos} minutos")
else:
    print("  Ninguno")
