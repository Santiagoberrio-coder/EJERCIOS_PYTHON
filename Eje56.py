"""Años bisiestos y cantidad de días de un mes."""


while True:
    try:
        mes = int(input("Mes (1-12): "))
        anio = int(input("Año: "))
        if mes < 1 or mes > 12:
            print("Mes no válido.")
            continue
        if anio <= 0:
            print("El año debe ser positivo.")
            continue
        break
    except ValueError:
        print("Ingresa mes y año como números enteros.")

bisiesto = (anio % 400 == 0) or (anio % 4 == 0 and not anio % 100 == 0)
if mes == 2:
    dias = 29 if bisiesto else 28
elif mes in (4, 6, 9, 11):
    dias = 30
else:
    dias = 31
print(f"{anio} {'sí es' if bisiesto else 'no es'} bisiesto.")
print(f"El mes {mes} tiene {dias} días.")
