"""Generador aleatorio de laberinto 10 x 10."""
import random


tamano = 10
laberinto = [["#" for _ in range(tamano)] for _ in range(tamano)]
laberinto[0][0] = "E"
laberinto[9][9] = "S"
for i in range(1, 9):
    for j in range(1, 9):
        laberinto[i][j] = "#" if random.random() < 0.30 else "."
laberinto[0][1] = "."
laberinto[1][0] = "."
laberinto[8][9] = "."
laberinto[9][8] = "."

for fila in laberinto:
    print(" ".join(fila))
