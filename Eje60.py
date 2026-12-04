"""Triaje médico preventivo por síntomas."""


preguntas = [
    ("¿Presenta fiebre alta?", 2),
    ("¿Tiene dificultad respiratoria?", 4),
    ("¿Tiene dolor intenso en el pecho?", 5),
    ("¿Los síntomas llevan más de 7 días?", 1),
    ("¿Tiene antecedentes médicos relevantes?", 2),
]

riesgo = 0
for texto, puntaje in preguntas:
    while True:
        respuesta = input(f"{texto} (s/n): ").strip().lower()
        if respuesta in {"s", "n"}:
            break
        print("Responde s o n.")
    if respuesta == "s":
        riesgo += puntaje

if riesgo >= 7:
    nivel = "Nivel 1 - Urgencia Vital (Rojo)"
elif riesgo >= 3:
    nivel = "Nivel 2 - Urgencia Alta (Naranja)"
else:
    nivel = "Nivel 3 - Consulta General (Verde)"

print(f"Puntaje de riesgo total: {riesgo}")
print(f"Clasificación: {nivel}")
