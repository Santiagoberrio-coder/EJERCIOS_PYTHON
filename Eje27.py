"""Análisis semanal de temperaturas máximas en cuatro ciudades."""


dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
ciudades = []
temperaturas = []
for fila in range(4):
    nombre = input(f"Nombre de la ciudad {fila + 1}: ").strip()
    while not nombre:
        nombre = input("El nombre no puede estar vacío: ").strip()
    ciudades.append(nombre)
    lecturas = []
    for dia in dias:
        while True:
            try:
                lecturas.append(float(input(f"Máxima en {nombre}, {dia} (°C): ")))
                break
            except ValueError:
                print("Ingresa una temperatura numérica.")
    temperaturas.append(lecturas)

print("\nTemperaturas máximas:")
print(f"{'Ciudad':<18}" + "".join(f"{dia[:3]:>10}" for dia in dias))
for ciudad, fila in zip(ciudades, temperaturas):
    print(f"{ciudad:<18}" + "".join(f"{valor:>10.1f}" for valor in fila))

promedios = [sum(fila) / len(fila) for fila in temperaturas]
for ciudad, promedio in zip(ciudades, promedios):
    print(f"Promedio semanal de {ciudad}: {promedio:.2f} °C")

maxima = max(max(fila) for fila in temperaturas)
fila_maxima = next(indice for indice, fila in enumerate(temperaturas) if maxima in fila)
columna_maxima = temperaturas[fila_maxima].index(maxima)
print(f"Máxima registrada: {maxima:.1f} °C en {ciudades[fila_maxima]}, {dias[columna_maxima]}")
indice_menor = min(range(len(promedios)), key=promedios.__getitem__)
print(f"Ciudad con menor promedio semanal: {ciudades[indice_menor]} ({promedios[indice_menor]:.2f} °C)")
