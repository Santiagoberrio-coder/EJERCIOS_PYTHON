"""Tarifa de estacionamiento por fracciones de tiempo."""


def leer_hora(etiqueta):
    while True:
        try:
            hora = int(input(f"Hora {etiqueta} (0-23): "))
            minuto = int(input(f"Minuto {etiqueta} (0-59): "))
            if 0 <= hora <= 23 and 0 <= minuto <= 59:
                return hora * 60 + minuto
            print("Hora o minuto fuera de rango.")
        except ValueError:
            print("Ingresa hora y minuto como enteros.")


entrada = leer_hora("de entrada")
salida = leer_hora("de salida")
minutos = salida - entrada
if minutos < 0:
    minutos += 24 * 60

if minutos == 0:
    total = 0
elif minutos <= 60:
    total = 3500
else:
    adicionales = minutos - 60
    fracciones = (adicionales + 14) // 15
    total = 3500 + fracciones * 1000

print(f"Tiempo total: {minutos} minutos")
print(f"Valor liquidado: ${total:,.0f}")
