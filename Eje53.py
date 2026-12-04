"""Contador de tipos de caracteres."""
import string


texto = input("Ingresa el texto a auditar: ")
vocales = set("aeiouáéíóúüAEIOUÁÉÍÓÚÜ")
conteo = {
    "Vocales": sum(caracter in vocales for caracter in texto),
    "Consonantes": sum(caracter.isalpha() and caracter not in vocales for caracter in texto),
    "Dígitos": sum(caracter.isdigit() for caracter in texto),
    "Espacios": sum(caracter.isspace() for caracter in texto),
    "Puntuación": sum(caracter in string.punctuation for caracter in texto),
}
total = len(texto)

for categoria, cantidad in conteo.items():
    porcentaje = cantidad / total * 100 if total else 0
    print(f"{categoria}: {cantidad} ({porcentaje:.2f}% del total)")
print(f"Total de caracteres: {total}")
