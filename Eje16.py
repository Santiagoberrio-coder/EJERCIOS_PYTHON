"""Sistema de turnos mediante cola FIFO."""


cola = []
siguiente_turno = 1

while True:
    print("\n1. Tomar turno  2. Atender turno  3. Ver cola  4. Salir")
    opcion = input("Opción: ").strip()
    if opcion == "1":
        turno = f"T-{siguiente_turno:03d}"
        siguiente_turno += 1
        cola.append(turno)
        print(f"Turno asignado: {turno}. Personas en espera: {len(cola)}")
    elif opcion == "2":
        if cola:
            atendido = cola.pop(0)
            print(f"Atendiendo {atendido}. Personas en espera: {len(cola)}")
        else:
            print("No hay personas en espera.")
    elif opcion == "3":
        print("Cola de espera:", ", ".join(cola) if cola else "vacía")
        print(f"Personas en espera: {len(cola)}")
    elif opcion == "4":
        print(f"Fin del sistema. Personas en espera: {len(cola)}")
        break
    else:
        print("Opción no válida.")
