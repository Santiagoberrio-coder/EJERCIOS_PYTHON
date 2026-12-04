"""Cifrado y descifrado César."""


def cesar(texto, desplazamiento):
    resultado = []
    for caracter in texto:
        if "a" <= caracter <= "z":
            base = ord("a")
            resultado.append(chr((ord(caracter) - base + desplazamiento) % 26 + base))
        elif "A" <= caracter <= "Z":
            base = ord("A")
            resultado.append(chr((ord(caracter) - base + desplazamiento) % 26 + base))
        else:
            resultado.append(caracter)
    return "".join(resultado)


mensaje = input("Mensaje: ")
while True:
    try:
        clave = int(input("Desplazamiento (1-25): "))
        if 1 <= clave <= 25:
            break
        print("La clave debe estar entre 1 y 25.")
    except ValueError:
        print("Ingresa un número entero.")

cifrado = cesar(mensaje, clave)
print(f"Mensaje cifrado: {cifrado}")
print(f"Mensaje descifrado: {cesar(cifrado, -clave)}")
