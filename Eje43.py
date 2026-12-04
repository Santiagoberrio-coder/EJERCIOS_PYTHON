"""Adivinanza de número oculto con máximo 7 intentos."""
import random


secreto = random.randint(1, 100)
acerto = False
for intento in range(1, 8):
    while True:
        try:
            supuesto = int(input(f"Intento {intento}/7: "))
            if 1 <= supuesto <= 100:
                break
            print("El número debe estar entre 1 y 100.")
        except ValueError:
            print("Ingresa un número entero.")
    if supuesto == secreto:
        acerto = True
        print(f"¡Correcto! Adivinaste en {intento} intento(s).")
        break
    print("Mayor" if secreto > supuesto else "Menor")

if not acerto:
    print(f"Agotaste los 7 intentos. El número secreto era {secreto}.")
