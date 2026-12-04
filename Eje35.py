"""Conversor entero a numeración romana."""


while True:
    try:
        numero = int(input("Número entero entre 1 y 3999: "))
        if 1 <= numero <= 3999:
            break
        print("El rango permitido es 1 a 3999.")
    except ValueError:
        print("Ingresa un número entero.")

pares = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]
restante = numero
resultado = ""
for valor, simbolo in pares:
    while restante >= valor:
        resultado += simbolo
        restante -= valor
print(f"{numero} en romano: {resultado}")
