"""Fibonacci iterativo y recursivo con contador de llamadas."""


operaciones_recursivas = 0


def fibonacci_iterativo(n):
    if n <= 1:
        return n
    anterior, actual = 0, 1
    for _ in range(2, n + 1):
        anterior, actual = actual, anterior + actual
    return actual


def fibonacci_recursivo(n):
    global operaciones_recursivas
    operaciones_recursivas += 1
    if n <= 1:
        return n
    return fibonacci_recursivo(n - 1) + fibonacci_recursivo(n - 2)


while True:
    try:
        n = int(input("Valor de n (Fibonacci): "))
        if n >= 0:
            break
        print("n no puede ser negativo.")
    except ValueError:
        print("Ingresa un número entero.")

operaciones_recursivas = 0
resultado_recursivo = fibonacci_recursivo(n)
resultado_iterativo = fibonacci_iterativo(n)
print(f"Fibonacci iterativo: {resultado_iterativo}")
print(f"Fibonacci recursivo: {resultado_recursivo}")
print(f"Operaciones/llamadas recursivas: {operaciones_recursivas}")
