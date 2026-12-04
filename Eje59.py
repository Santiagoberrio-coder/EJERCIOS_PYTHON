"""Cálculo de velocidad con manejo de excepciones."""


try:
    distancia = float(input("Distancia recorrida (metros): "))
    tiempo = float(input("Tiempo transcurrido (segundos): "))
except ValueError:
    print("Error: la distancia y el tiempo deben ser valores numéricos.")
else:
    try:
        velocidad_ms = distancia / tiempo
        velocidad_kmh = velocidad_ms * 3.6
        print(f"Velocidad promedio: {velocidad_ms:.2f} m/s")
        print(f"Velocidad promedio: {velocidad_kmh:.2f} km/h")
    except ZeroDivisionError:
        print("Error: el tiempo no puede ser igual a cero.")
