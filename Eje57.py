"""Conteo de votos para 4 candidatos."""


votos = {1: 0, 2: 0, 3: 0, 4: 0}
nulos = 0
print("Ingresa votos 1-4, 0 para blanco/nulo, o -1 para terminar.")
while True:
    try:
        voto = int(input("Voto: "))
        if voto == -1:
            break
        if voto in votos:
            votos[voto] += 1
        elif voto == 0:
            nulos += 1
        else:
            print("Voto no válido.")
    except ValueError:
        print("Ingresa un número entero.")

total_registrado = sum(votos.values()) + nulos
validos = sum(votos.values())
print("\nConteo:")
for candidato, cantidad in votos.items():
    porcentaje = cantidad / validos * 100 if validos else 0
    print(f"Candidato {candidato}: {cantidad} votos ({porcentaje:.2f}% válidos)")
print(f"Votos blanco/nulos: {nulos}")
print(f"Total registrado: {total_registrado}")

if not validos:
    print("No hay votos válidos para determinar un ganador.")
else:
    ranking = sorted(votos.items(), key=lambda item: (-item[1], item[0]))
    ganador, cantidad = ranking[0]
    if cantidad / validos > 0.5:
        print(f"Ganador con mayoría absoluta: Candidato {ganador}")
    else:
        print(f"Se requiere segunda vuelta: Candidatos {ranking[0][0]} y {ranking[1][0]}")
