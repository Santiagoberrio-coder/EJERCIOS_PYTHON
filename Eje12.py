"""Búsqueda de números primos dentro de un rango."""


def es_primo(numero):
    if numero < 2:
        return False
    divisor = 2
    while divisor * divisor <= numero:
        if numero % divisor == 0:
            return False
        divisor += 1
    return True


while True:
    try:
        inicio = int(input("Inicio del rango (entero positivo): "))
        fin = int(input("Fin del rango (entero positivo): "))
        if inicio <= 0 or fin <= 0 or inicio > fin:
            print("Ambos deben ser positivos y el inicio no puede superar al fin.")
            continue
        break
    except ValueError:
        print("Ingresa números enteros.")

primos = [numero for numero in range(inicio, fin + 1) if es_primo(numero)]
print("Números primos:", primos)
print(f"Cantidad encontrada: {len(primos)}")
