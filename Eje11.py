"""Evaluador de nota ponderada en tres cortes."""


def leer_nota(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 5:
                return nota
            print("La nota debe estar entre 0.0 y 5.0.")
        except ValueError:
            print("Ingresa una nota válida.")


cortes = []
for corte in range(1, 4):
    parcial = leer_nota(f"Nota del parcial del corte {corte}: ")
    taller = leer_nota(f"Nota del taller del corte {corte}: ")
    cortes.append((parcial + taller) / 2)

nota_final = cortes[0] * 0.30 + cortes[1] * 0.30 + cortes[2] * 0.40
print("\nNotas acumuladas por corte (promedio de parcial y taller):")
for indice, nota in enumerate(cortes, start=1):
    print(f"  Corte {indice}: {nota:.2f}")
print(f"Nota definitiva: {nota_final:.2f}")
if nota_final >= 3:
    print("Resultado: Aprueba")
elif nota_final >= 2:
    print("Resultado: Habilita")
else:
    print("Resultado: Reprueba")

necesaria = (3 - cortes[0] * 0.30 - cortes[1] * 0.30) / 0.40
if necesaria <= 0:
    print("Para alcanzar 3.0, ya no necesita nota adicional en el corte 3.")
elif necesaria <= 5:
    print(f"Con los dos primeros cortes, necesita {necesaria:.2f} en el corte 3 para llegar a 3.0.")
else:
    print(f"Necesitaría {necesaria:.2f} en el corte 3 para llegar a 3.0; no es posible con escala máxima de 5.0.")
