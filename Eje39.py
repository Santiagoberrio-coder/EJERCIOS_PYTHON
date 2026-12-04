"""Subcadena común más larga consecutiva."""


primera = input("Primera cadena: ")
segunda = input("Segunda cadena: ")
mejor = ""

for inicio in range(len(primera)):
    for fin in range(inicio + 1, len(primera) + 1):
        subcadena = primera[inicio:fin]
        if subcadena in segunda and len(subcadena) > len(mejor):
            mejor = subcadena

print(f"Subcadena común más larga: '{mejor}'")
print(f"Longitud: {len(mejor)}")
