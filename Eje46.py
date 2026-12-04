"""Conversión manual de decimal a binario y hexadecimal."""


while True:
    try:
        numero = int(input("Número entero positivo decimal: "))
        if numero >= 0:
            break
        print("El número debe ser positivo o cero.")
    except ValueError:
        print("Ingresa un número entero.")

if numero == 0:
    binario = "0"
else:
    resto = numero
    bits = []
    while resto > 0:
        bits.append(str(resto % 2))
        resto //= 2
    binario = "".join(reversed(bits))

digitos_hex = "0123456789ABCDEF"
if numero == 0:
    hexadecimal = "0"
else:
    resto = numero
    residuos = []
    while resto > 0:
        residuos.append(digitos_hex[resto % 16])
        resto //= 16
    hexadecimal = "".join(reversed(residuos))

print(f"Binario: {binario}")
print(f"Hexadecimal: {hexadecimal}")
