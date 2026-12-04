"""Procesador estadístico de logs HTTP con exportación del resumen."""


def analizar_linea(linea, numero):
    partes = linea.split()
    if len(partes) < 4:
        raise ValueError(f"La línea {numero} no contiene IP, método, ruta y código.")
    try:
        codigo = int(partes[-1])
    except ValueError as error:
        raise ValueError(f"El código de estado en la línea {numero} no es numérico.") from error
    return partes[0], codigo


nombre_archivo = input("Archivo de logs (Enter para usar datos de ejemplo): ").strip()
if nombre_archivo:
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
    except OSError as error:
        print(f"No se pudo leer el archivo: {error}")
        raise SystemExit(1)
else:
    lineas = [
        "192.168.1.10 GET / 200",
        "192.168.1.11 POST /login 500",
        "192.168.1.10 GET /perfil 404",
        "10.0.0.5 GET /datos 200",
        "192.168.1.11 GET /recurso 404",
        "192.168.1.11 GET / 503",
    ]

peticiones = []
try:
    for numero, linea in enumerate(lineas, start=1):
        if linea.strip():
            peticiones.append(analizar_linea(linea, numero))
except ValueError as error:
    print(f"Error en el log: {error}")
    raise SystemExit(1)

total = len(peticiones)
exitosas = sum(codigo == 200 for _, codigo in peticiones)
errores_por_ip = {}
for ip, codigo in peticiones:
    if 400 <= codigo <= 599:
        errores_por_ip[ip] = errores_por_ip.get(ip, 0) + 1
top_ips = sorted(errores_por_ip.items(), key=lambda elemento: (-elemento[1], elemento[0]))[:3]
porcentaje = exitosas / total * 100 if total else 0

reporte = [
    f"Total de peticiones: {total}",
    f"Respuestas 200: {exitosas} ({porcentaje:.2f}%)",
    "Top 3 IP con más respuestas de error (4xx/5xx):",
]
reporte.extend(f"  {ip}: {cantidad}" for ip, cantidad in top_ips)
if not top_ips:
    reporte.append("  Sin errores registrados")
texto_reporte = "\n".join(reporte)
print("\n" + texto_reporte)
try:
    with open("reporte_logs.txt", "w", encoding="utf-8") as archivo:
        archivo.write(texto_reporte + "\n")
    print("Resumen exportado a reporte_logs.txt")
except OSError as error:
    print(f"No se pudo exportar el resumen: {error}")
