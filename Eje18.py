"""Diferencia entre fechas sin usar bibliotecas de fechas."""


def es_bisiesto(anio):
    return anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0)


def dias_en_mes(mes, anio):
    dias = [31, 29 if es_bisiesto(anio) else 28, 31, 30, 31, 30,
            31, 31, 30, 31, 30, 31]
    return dias[mes - 1]


def validar_fecha(dia, mes, anio):
    return anio >= 1 and 1 <= mes <= 12 and 1 <= dia <= dias_en_mes(mes, anio)


def dia_ordinal(dia, mes, anio):
    total = sum(dias_en_mes(m, anio) for m in range(1, mes))
    return total + dia


def dias_antes_del_anio(anio):
    anterior = anio - 1
    return 365 * anterior + anterior // 4 - anterior // 100 + anterior // 400


def leer_fecha(etiqueta):
    while True:
        try:
            dia = int(input(f"Día de {etiqueta}: "))
            mes = int(input(f"Mes de {etiqueta}: "))
            anio = int(input(f"Año de {etiqueta}: "))
            if validar_fecha(dia, mes, anio):
                return dia, mes, anio
            print("Fecha inválida.")
        except ValueError:
            print("Ingresa día, mes y año como números enteros.")


fecha1 = leer_fecha("la primera fecha")
fecha2 = leer_fecha("la segunda fecha")
numero1 = dias_antes_del_anio(fecha1[2]) + dia_ordinal(*fecha1)
numero2 = dias_antes_del_anio(fecha2[2]) + dia_ordinal(*fecha2)
print(f"Días transcurridos entre las fechas: {abs(numero2 - numero1)}")
