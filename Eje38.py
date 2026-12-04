"""Censura de palabras ofensivas preservando puntuación."""
import re


prohibidas = {"idiota", "estupido", "tonto", "basura"}
comentario = input("Escribe el comentario: ")

def censurar(coincidencia):
    palabra = coincidencia.group(0)
    if palabra.lower() in prohibidas:
        return "*" * len(palabra)
    return palabra

censurado = re.sub(r"[A-Za-zÀ-ÿ]+", censurar, comentario)
print("Comentario censurado:", censurado)
