"""Simulador de retiro en cajero con desglose mínimo de billetes."""


while True:
    try:
        saldo = int(input("Saldo disponible ($): "))
        monto = int(input("Monto a retirar ($): "))
        if saldo < 0 or monto <= 0:
            print("El saldo no puede ser negativo y el retiro debe ser positivo.")
        elif monto > saldo:
            print("Fondos insuficientes.")
        elif monto % 10_000 != 0:
            print("El monto debe ser múltiplo de $10.000.")
        else:
            break
    except ValueError:
        print("Ingresa valores enteros.")

restante = monto
print("Desglose de billetes:")
for denominacion in (100_000, 50_000, 20_000, 10_000):
    cantidad = restante // denominacion
    restante %= denominacion
    print(f"${denominacion:>7,}: {cantidad}")
print(f"Total entregado: ${monto:,.0f}")
