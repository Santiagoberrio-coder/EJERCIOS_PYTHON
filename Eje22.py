"""Sistema de scoring para evaluación de riesgo crediticio."""


def leer_float(mensaje, minimo=None):
    while True:
        try:
            valor = float(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"El valor debe ser al menos {minimo}.")
                continue
            return valor
        except ValueError:
            print("Ingresa un número válido.")


salario = leer_float("Salario mensual ($): ", 0)
deuda = leer_float("Deuda mensual actual ($): ", 0)
while salario == 0 and deuda > 0:
    print("No puede haber deuda positiva con ingresos iguales a cero.")
    deuda = leer_float("Deuda mensual actual ($): ", 0)
while True:
    try:
        edad = int(input("Edad en años: "))
        if edad >= 0:
            break
        print("La edad no puede ser negativa.")
    except ValueError:
        print("Ingresa una edad entera.")
respuesta_crediticia = input("¿Tiene experiencia crediticia positiva? (s/n): ").strip().lower()
while respuesta_crediticia not in {"s", "n"}:
    respuesta_crediticia = input("Responde s o n: ").strip().lower()

puntajes = {
    "Salario superior a $4.000.000": 30 if salario > 4_000_000 else 0,
    "Endeudamiento inferior al 30%": 30 if salario > 0 and deuda / salario < 0.30 else 0,
    "Experiencia crediticia positiva": 25 if respuesta_crediticia == "s" else 0,
    "Edad superior a 25 años": 15 if edad > 25 else 0,
}
total = sum(puntajes.values())
print("\nDesglose de puntajes:")
for categoria, puntos in puntajes.items():
    print(f"  {categoria}: {puntos} puntos")
print(f"Puntaje total: {total}/100")
if total > 80:
    print("Clasificación: Aprobado")
elif total >= 50:
    print("Clasificación: Revisión manual")
else:
    print("Clasificación: Rechazado")
