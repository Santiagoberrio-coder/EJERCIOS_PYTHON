"""Evaluador de expresiones en notación polaca inversa."""


expresion = input("Expresión RPN separada por espacios: ").strip()
pila = []
resultado = None

try:
    for token in expresion.split():
        if token in "+-*/":
            if len(pila) < 2:
                raise ValueError("Faltan operandos para el operador.")
            derecho = pila.pop()
            izquierdo = pila.pop()
            if token == "+":
                valor = izquierdo + derecho
            elif token == "-":
                valor = izquierdo - derecho
            elif token == "*":
                valor = izquierdo * derecho
            else:
                if derecho == 0:
                    raise ZeroDivisionError
                valor = izquierdo / derecho
            pila.append(valor)
        else:
            pila.append(float(token))
    if len(pila) != 1:
        raise ValueError("La expresión contiene elementos sobrantes.")
    resultado = pila[0]
except ValueError as error:
    print(f"Error en la expresión: {error}")
except ZeroDivisionError:
    print("Error: división entre cero.")

if resultado is not None:
    print(f"Resultado: {resultado:g}")
