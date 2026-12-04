"""Seguimiento de cumplimiento y rachas de hábitos durante 30 días."""


cumplimientos = []
for dia in range(1, 31):
    while True:
        respuesta = input(f"Día {dia}: cumplió la meta? (1=sí, 0=no): ").strip()
        if respuesta in {"0", "1"}:
            cumplimientos.append(int(respuesta))
            break
        print("Ingresa 1 o 0.")

racha_actual = {0: 0, 1: 0}
racha_maxima = {0: 0, 1: 0}
for valor in cumplimientos:
    racha_actual[valor] += 1
    racha_actual[1 - valor] = 0
    racha_maxima[valor] = max(racha_maxima[valor], racha_actual[valor])

total_cumplidos = sum(cumplimientos)
print(f"\nDías cumplidos: {total_cumplidos}/30")
print(f"Racha más larga de cumplimiento: {racha_maxima[1]} días")
print(f"Racha más larga de incumplimiento: {racha_maxima[0]} días")
print(f"Porcentaje de éxito mensual: {total_cumplidos / 30 * 100:.2f}%")
