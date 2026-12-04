"""Generador de contraseñas aleatorias con categorías seleccionables."""
import secrets
import string


categorias = {
    "mayúsculas": string.ascii_uppercase,
    "minúsculas": string.ascii_lowercase,
    "números": string.digits,
    "símbolos": "!@#$%^&*()-_=+[]{};:,.?/|~",
}

while True:
    try:
        longitud = int(input("Longitud de la contraseña (mínimo 8): "))
        if longitud >= 8:
            break
        print("La longitud debe ser de al menos 8.")
    except ValueError:
        print("Ingresa un número entero.")

seleccionadas = []
for nombre in categorias:
    respuesta = input(f"Incluir {nombre}? (s/n): ").strip().lower()
    while respuesta not in {"s", "n"}:
        respuesta = input("Responde s o n: ").strip().lower()
    if respuesta == "s":
        seleccionadas.append(categorias[nombre])

if not seleccionadas:
    print("Debes seleccionar al menos un tipo de carácter.")
elif longitud < len(seleccionadas):
    print(f"La longitud debe ser al menos {len(seleccionadas)} para incluir todos los tipos.")
else:
    generador = secrets.SystemRandom()
    contrasena = [generador.choice(grupo) for grupo in seleccionadas]
    conjunto = "".join(seleccionadas)
    contrasena.extend(generador.choice(conjunto) for _ in range(longitud - len(contrasena)))
    generador.shuffle(contrasena)
    contrasena = "".join(contrasena)
    tipos_presentes = sum(any(caracter in grupo for caracter in contrasena) for grupo in seleccionadas)
    if longitud >= 16 and tipos_presentes >= 3:
        fortaleza = "Alta"
    elif longitud >= 12 and tipos_presentes >= 2:
        fortaleza = "Media"
    else:
        fortaleza = "Básica"
    print(f"Contraseña generada: {contrasena}")
    print(f"Fortaleza estimada: {fortaleza}")
