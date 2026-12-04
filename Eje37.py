"""Nota final ponderada con validación del 100%."""


while True:
    try:
        cantidad = int(input("Cantidad de evaluaciones: "))
        if cantidad > 0:
            break
        print("Debe haber al menos una evaluación.")
    except ValueError:
        print("Ingresa un número entero.")

porcentajes = []
for indice in range(cantidad):
    while True:
        try:
            porcentaje = float(input(f"Porcentaje de la evaluación {indice + 1} (%): "))
            if 0 <= porcentaje <= 100:
                porcentajes.append(porcentaje)
                break
            print("El porcentaje debe estar entre 0 y 100.")
        except ValueError:
            print("Ingresa un número válido.")

if abs(sum(porcentajes) - 100) > 1e-9:
    print(f"Error: los porcentajes suman {sum(porcentajes):.2f}%, no 100%.")
else:
    nota_final = 0
    for indice, porcentaje in enumerate(porcentajes, start=1):
        while True:
            try:
                nota = float(input(f"Nota obtenida en evaluación {indice} (0.0 a 5.0): "))
                if 0 <= nota <= 5:
                    break
                print("La nota debe estar entre 0.0 y 5.0.")
            except ValueError:
                print("Ingresa una nota válida.")
        nota_final += nota * porcentaje / 100
    print(f"Nota final obtenida: {nota_final:.2f}")
