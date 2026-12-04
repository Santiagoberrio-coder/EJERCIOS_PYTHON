"""Calculadora de IMC con clasificación."""


def leer_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor <= 0:
                print("El valor debe ser estrictamente positivo.")
                continue
            return valor
        except ValueError:
            print("Ingresa un número válido.")


peso = leer_positivo("Peso en kilogramos: ")
estatura = leer_positivo("Estatura en metros: ")
while estatura > 3:
    print("La estatura parece estar en centímetros; ingrésala en metros (por ejemplo, 1.70).")
    estatura = leer_positivo("Estatura en metros: ")

imc = peso / (estatura ** 2)
if imc < 18.5:
    clasificacion = "Bajo peso"
elif imc < 25:
    clasificacion = "Normal"
elif imc < 30:
    clasificacion = "Sobrepeso"
else:
    clasificacion = "Obesidad"

print(f"IMC: {imc:.2f}")
print(f"Clasificación: {clasificacion}")