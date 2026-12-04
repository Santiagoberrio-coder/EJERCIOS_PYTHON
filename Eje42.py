"""Evaluación de polinomios mediante el método de Horner."""


texto = input("Coeficientes separados por comas (de mayor a menor): ")
try:
    coeficientes = [float(valor.strip()) for valor in texto.split(",") if valor.strip()]
    if not coeficientes:
        raise ValueError
    x = float(input("Valor de x: "))
except ValueError:
    print("Entrada inválida.")
    raise SystemExit(1)

resultado = 0
for coeficiente in coeficientes:
    resultado = resultado * x + coeficiente
print(f"P({x:g}) = {resultado:.6g}")
