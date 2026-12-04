"""Carrera de dados hasta la casilla 50."""
import random


posiciones = [0, 0]
trampas = {15, 30, 45}
turno = 0

while True:
    jugador = turno % 2
    dado = random.randint(1, 6)
    posiciones[jugador] += dado
    if posiciones[jugador] in trampas:
        posiciones[jugador] -= 5
        if posiciones[jugador] < 0:
            posiciones[jugador] = 0
        print(f"Jugador {jugador + 1} cayó en una trampa y retrocede.")
    print(f"Jugador {jugador + 1}: sacó {dado}, posición {posiciones[jugador]}")

    if posiciones[jugador] >= 50:
        print(f"¡Gana el Jugador {jugador + 1}!")
        break
    if dado != 6:
        turno += 1
