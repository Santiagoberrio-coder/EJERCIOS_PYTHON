"""Tabla de amortización de cuota fija (sistema francés)."""
from decimal import Decimal, ROUND_HALF_UP
from decimal import InvalidOperation


CENTAVO = Decimal("0.01")


def leer_decimal_positivo(mensaje, permitir_cero=False):
    while True:
        try:
            valor = Decimal(input(mensaje))
            if valor > 0 or (permitir_cero and valor == 0):
                return valor
            print("Ingresa un valor positivo.")
        except (InvalidOperation, ValueError):
            print("Ingresa un número válido.")


def dinero(valor):
    return valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)


prestamo = dinero(leer_decimal_positivo("Monto del préstamo: $"))
tasa_pct = leer_decimal_positivo("Tasa de interés mensual (%; 0 si no aplica): ", permitir_cero=True)
while True:
    try:
        plazo = int(input("Plazo en meses: "))
        if plazo > 0:
            break
        print("El plazo debe ser mayor que cero.")
    except ValueError:
        print("Ingresa un número entero.")

tasa = tasa_pct / Decimal(100)
if tasa == 0:
    cuota = dinero(prestamo / plazo)
else:
    factor = (1 + tasa) ** plazo
    cuota = dinero(prestamo * tasa * factor / (factor - 1))

saldo = prestamo
print(f"\nCuota mensual estimada: ${cuota:,.2f}")
print(f"{'Mes':>4} {'Saldo inicial':>18} {'Cuota':>14} {'Interés':>14} {'Abono capital':>16} {'Saldo final':>16}")
for periodo in range(1, plazo + 1):
    saldo_inicial = saldo
    interes = dinero(saldo_inicial * tasa)
    pago = dinero(saldo_inicial + interes) if periodo == plazo else cuota
    abono = pago - interes
    saldo = dinero(saldo_inicial - abono)
    if periodo == plazo:
        saldo = Decimal("0.00")
    print(
        f"{periodo:>4} ${saldo_inicial:>17,.2f} ${pago:>13,.2f} "
        f"${interes:>13,.2f} ${abono:>15,.2f} ${saldo:>15,.2f}"
    )
