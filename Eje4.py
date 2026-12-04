"""Validador estructural de tarjetas de 16 dígitos mediante Luhn."""


entrada = input("Número de tarjeta (16 dígitos; puedes usar espacios o guiones): ")
numero = entrada.replace(" ", "").replace("-", "")
if len(numero) != 16 or not numero.isdigit():
    print("Entrada inválida: deben ser exactamente 16 dígitos.")
else:
    suma = 0
    digitos = [int(digito) for digito in numero]
    for indice, digito in enumerate(reversed(digitos)):
        if indice % 2 == 1:
            digito *= 2
            if digito > 9:
                digito -= 9
        suma += digito

    if suma % 10 == 0:
        print("Número estructuralmente válido según Luhn.")
    else:
        print("Número inválido según Luhn.")
