"""Conversor de temperatura Celsius, Fahrenheit y Kelvin."""


while True:
    try:
        celsius = float(input("Temperatura en °C: "))
        break
    except ValueError:
        print("Ingresa un número válido.")

fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
print(f"Celsius:    {celsius:.2f} °C")
print(f"Fahrenheit: {fahrenheit:.2f} °F")
print(f"Kelvin:     {kelvin:.2f} K")
if celsius < -273.15:
    print("Advertencia: la temperatura está por debajo del cero absoluto.")
