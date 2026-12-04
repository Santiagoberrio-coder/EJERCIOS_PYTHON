"""Analizador de frecuencias de palabras."""
import string


texto = input("Escribe un párrafo: ").lower()
for signo in string.punctuation + "¿¡":
    texto = texto.replace(signo, " ")

palabras = texto.split()
frecuencias = {}
for palabra in palabras:
    frecuencias[palabra] = frecuencias.get(palabra, 0) + 1

print(f"Cantidad total de palabras: {len(palabras)}")
print(f"Cantidad de palabras únicas: {len(frecuencias)}")
print("Frecuencias:")
for palabra, cantidad in sorted(frecuencias.items()):
    print(f"  {palabra}: {cantidad}")
if frecuencias:
    mayor = max(frecuencias.values())
    mas_frecuentes = [palabra for palabra, cantidad in frecuencias.items() if cantidad == mayor]
    print(f"Palabra(s) más frecuente(s), {mayor} vez/veces: {', '.join(mas_frecuentes)}")
else:
    print("No se encontraron palabras.")
