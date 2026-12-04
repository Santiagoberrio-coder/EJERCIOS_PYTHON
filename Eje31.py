"""Validador de símbolos de agrupación mediante pila."""


expresion = input("Expresa la expresión matemática: ")
pila = []
pares = {")": "(", "]": "[", "}": "{"}
simbolo_apertura = set(pares.values())
valida = True

for indice, simbolo in enumerate(expresion):
    if simbolo in simbolo_apertura:
        pila.append(simbolo)
    elif simbolo in pares:
        if not pila or pila[-1] != pares[simbolo]:
            valida = False
            print(f"Error: el símbolo '{simbolo}' en la posición {indice} no tiene apertura coincidente.")
            break
        pila.pop()

if valida and pila:
    valida = False
    print("Error: quedaron símbolos de apertura sin cerrar:", "".join(pila))
if valida:
    print("La expresión tiene una sintaxis de agrupación válida.")
else:
    print("La expresión tiene una sintaxis de agrupación inválida.")
