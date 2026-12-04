"""Calculadora de propina y reparto de cuenta."""


def leer_float(mensaje, minimo=0):
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= minimo:
                return valor
            print(f"El valor debe ser al menos {minimo}.")
        except ValueError:
            print("Ingresa un número válido.")


consumo = leer_float("Consumo total: $")
porcentaje = leer_float("Porcentaje de propina (por ejemplo, 10): ")
while True:
    try:
        personas = int(input("Cantidad de personas: "))
        if personas > 0:
            break
        print("Debe haber al menos una persona.")
    except ValueError:
        print("Ingresa un número entero.")

propina = consumo * porcentaje / 100
total = consumo + propina
individual = total / personas
print(f"\nPropina: ${propina:.2f}")
print(f"Total a pagar: ${total:.2f}")
print(f"Cuota por persona: ${individual:.2f}")
