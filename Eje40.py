"""Simulador de plan de ahorro mensual."""


def leer_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("El valor debe ser positivo.")
        except ValueError:
            print("Ingresa un número válido.")


meta = leer_positivo("Meta de ahorro: $")
abono = leer_positivo("Abono mensual: $")
saldo = 0.0
mes = 0

print(f"{'Mes':>4} {'Saldo acumulado':>18} {'Porcentaje':>12}")
while saldo < meta:
    mes += 1
    ultimo_abono = min(abono, meta - saldo)
    saldo += ultimo_abono
    porcentaje = min(saldo / meta * 100, 100)
    print(f"{mes:>4} ${saldo:>16,.2f} {porcentaje:>11.2f}%")
print(f"\nMeta alcanzada en {mes} mes(es).")
