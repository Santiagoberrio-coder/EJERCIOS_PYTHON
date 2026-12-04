"""Verificador de palíndromos y anagramas."""


frase = input("Ingresa una palabra o frase para verificar si es palíndroma: ")
normalizada = "".join(frase.lower().split())
if normalizada == normalizada[::-1]:
    print("La frase es palíndroma (ignorando espacios y mayúsculas).")
else:
    print("La frase no es palíndroma.")

primera = input("\nPrimera palabra o frase para comparar: ")
segunda = input("Segunda palabra o frase: ")
letras1 = sorted("".join(primera.lower().split()))
letras2 = sorted("".join(segunda.lower().split()))
if letras1 == letras2:
    print("Las entradas son anagramas.")
else:
    print("Las entradas no son anagramas.")
