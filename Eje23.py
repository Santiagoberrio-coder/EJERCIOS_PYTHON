"""Calculadora de áreas y perímetros para figuras geométricas 2D."""
import math


def leer_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("La dimensión debe ser positiva.")
        except ValueError:
            print("Ingresa un número válido.")


print("1. Círculo  2. Triángulo  3. Rectángulo  4. Trapecio")
opcion = input("Selecciona una figura: ").strip()
if opcion == "1":
    radio = leer_positivo("Radio: ")
    area = math.pi * radio ** 2
    perimetro = 2 * math.pi * radio
elif opcion == "2":
    a = leer_positivo("Lado 1: ")
    b = leer_positivo("Lado 2: ")
    c = leer_positivo("Lado 3: ")
    while a + b <= c or a + c <= b or b + c <= a:
        print("Las longitudes no forman un triángulo.")
        a = leer_positivo("Lado 1: ")
        b = leer_positivo("Lado 2: ")
        c = leer_positivo("Lado 3: ")
    semiperimetro = (a + b + c) / 2
    area = math.sqrt(semiperimetro * (semiperimetro - a) * (semiperimetro - b) * (semiperimetro - c))
    perimetro = a + b + c
elif opcion == "3":
    ancho = leer_positivo("Ancho: ")
    alto = leer_positivo("Alto: ")
    area = ancho * alto
    perimetro = 2 * (ancho + alto)
elif opcion == "4":
    base_mayor = leer_positivo("Base mayor: ")
    base_menor = leer_positivo("Base menor: ")
    lado1 = leer_positivo("Lado no paralelo 1: ")
    lado2 = leer_positivo("Lado no paralelo 2: ")
    altura = leer_positivo("Altura perpendicular: ")
    if altura > lado1 or altura > lado2:
        print("Advertencia: altura mayor que un lado; revisa las dimensiones.")
    area = (base_mayor + base_menor) * altura / 2
    perimetro = base_mayor + base_menor + lado1 + lado2
else:
    print("Opción no válida.")
    raise SystemExit(1)

print(f"Área: {area:.2f}")
print(f"Perímetro: {perimetro:.2f}")
