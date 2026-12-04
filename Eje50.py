"""Clasificador geométrico de triángulos."""


def leer_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("La longitud debe ser positiva.")
        except ValueError:
            print("Ingresa un número válido.")


a = leer_positivo("Lado 1: ")
b = leer_positivo("Lado 2: ")
c = leer_positivo("Lado 3: ")

if a + b <= c or a + c <= b or b + c <= a:
    print("Las medidas no forman un triángulo válido.")
else:
    lados = sorted([a, b, c])
    if a == b == c:
        clasificacion_lados = "Equilátero"
    elif a == b or a == c or b == c:
        clasificacion_lados = "Isósceles"
    else:
        clasificacion_lados = "Escaleno"

hipotenusa = lados[2]
cateto1, cateto2 = lados[0], lados[1]
rectangulo = abs(cateto1 ** 2 + cateto2 ** 2 - hipotenusa ** 2) < 1e-9
print(f"Clasificación por lados: {clasificacion_lados}")
print("Clasificación adicional: Triángulo rectángulo" if rectangulo else "Clasificación adicional: No es rectángulo")
