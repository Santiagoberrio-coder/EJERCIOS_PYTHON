"""Compresor y descompresor RLE con formato carácter:contador;."""


def comprimir(texto):
    if not texto:
        return ""
    partes = []
    caracter_actual = texto[0]
    contador = 1
    for caracter in texto[1:]:
        if caracter == caracter_actual:
            contador += 1
        else:
            partes.append(f"{caracter_actual}:{contador};")
            caracter_actual = caracter
            contador = 1
    partes.append(f"{caracter_actual}:{contador};")
    return "".join(partes)


def descomprimir(cadena):
    resultado = []
    for token in cadena.split(";"):
        if not token:
            continue
        caracter, cantidad = token.rsplit(":", 1)
        if len(caracter) != 1 or not cantidad.isdigit() or int(cantidad) <= 0:
            raise ValueError("La cadena comprimida no tiene el formato esperado.")
        resultado.append(caracter * int(cantidad))
    return "".join(resultado)


original = input("Cadena para comprimir: ")
comprimida = comprimir(original)
print(f"Cadena comprimida: {comprimida}")
if original:
    porcentaje = (1 - len(comprimida) / len(original)) * 100
    print(f"Variación de longitud: {porcentaje:.2f}%")
    if porcentaje < 0:
        print("La representación RLE ocupa más caracteres que el texto original.")
print(f"Cadena descomprimida: {descomprimir(comprimida)}")
