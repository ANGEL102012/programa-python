# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022) - Grupo 213022_1129
Fase 5 - Evaluación Final POA - Problema 5
Estudiante: Angel Esteban Patiño Giron

Descripción:
Una matriz registra las horas trabajadas por un equipo durante la semana
con el formato [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes].
El programa calcula el total de horas semanales por persona y clasifica
su jornada laboral:
    - Total > 40 horas  -> "Sobretiempo"
    - Total <= 40 horas -> "Horario estándar"
"""

# Constante: umbral de horas semanales para la clasificación
UMBRAL_HORAS = 40

# Matriz de datos: 4 recursos, cada fila = [Nombre, Lun, Mar, Mié, Jue, Vie]
horas_equipo = [
    ["Ana Torres",    8, 9, 8,  10, 9],   # 44 horas
    ["Carlos Ruiz",   8, 8, 8,  8,  8],   # 40 horas
    ["Laura Gómez",   7, 6, 8,  7,  6],   # 34 horas
    ["Miguel Pérez", 10, 9, 11, 9, 10],   # 49 horas
]


def calcular_jornada(fila):
    """
    Recibe una fila de la matriz y retorna una tupla con:
    (total de horas semanales, clasificación de la jornada).
    """
    total = 0
    # Estructura repetitiva: recorre las horas de lunes a viernes (índices 1 a 5)
    for dia in range(1, len(fila)):
        total = total + fila[dia]

    # Estructura condicional: clasificación según el umbral
    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 62)
    print("     INFORME SEMANAL DE HORAS TRABAJADAS POR RECURSO")
    print("=" * 62)
    print(f"{'Recurso':<18}{'Total horas':>12}   {'Clasificación':<20}")
    print("-" * 62)

    for fila in matriz:
        nombre = fila[0]
        total, clasificacion = calcular_jornada(fila)
        print(f"{nombre:<18}{total:>12}   {clasificacion:<20}")

    print("-" * 62)
    print(f"Umbral utilizado: más de {UMBRAL_HORAS} horas = Sobretiempo")
    print("=" * 62)


# Programa principal
if __name__ == "__main__":
    mostrar_informe(horas_equipo)
