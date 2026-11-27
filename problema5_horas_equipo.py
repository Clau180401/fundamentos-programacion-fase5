"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (Código: 213022)
Actividad: Fase 5 - Evaluación Final POA
Problema 5: Cálculo de horas semanales y clasificación de jornada laboral.
"""

def calcular_horas_semanales(horas_diarias):
    """
    Recibe una lista con las horas trabajadas de lunes a viernes
    y retorna la suma total de horas de la semana.
    """
    total = 0
    for horas in horas_diarias:
        total += horas
    return total


def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral según el umbral de 40 horas semanales.
    Retorna 'Sobretiempo' si supera las 40 horas, o 'Horario estándar' en caso contrario.
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_reporte(matriz_equipo):
    """
    Recorre la matriz del equipo, procesa cada recurso usando las funciones
    modulares e imprime el informe final en consola.
    """
    print("=" * 65)
    print(f"{'RECURSO':<20} | {'TOTAL HORAS':<15} | {'CLASIFICACIÓN JORNADA':<25}")
    print("=" * 65)

    for fila in matriz_equipo:
        # Extraemos el nombre (índice 0) y las horas de Lunes a Viernes (índices 1 al 5)
        nombre_recurso = fila[0]
        horas_semana = fila[1:]

        # Llamamos a las funciones para calcular y clasificar
        total_horas = calcular_horas_semanales(horas_semana)
        clasificacion = clasificar_jornada(total_horas)

        # Mostramos el resultado formateado
        print(f"{nombre_recurso:<20} | {total_horas:<15} | {clasificacion:<25}")

    print("=" * 65)


# --- BLOQUE PRINCIPAL DE EJECUCIÓN ---
if __name__ == "__main__":
    # Matriz con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_trabajadores = [
        ["Carlos Mendoza", 8, 8, 8, 8, 8],     # Total: 40 -> Horario estándar
        ["Laura Gómez", 9, 9, 8, 9, 8],        # Total: 43 -> Sobretiempo
        ["Andrés Rojas", 7, 8, 7, 8, 8],       # Total: 38 -> Horario estándar
        ["Sofía Martínez", 10, 8, 9, 8, 7]     # Total: 42 -> Sobretiempo
    ]

    print("\nREPORTE SEMANAL DE HORAS TRABAJADAS - EQUIPO DE TRABAJO\n")
    generar_reporte(matriz_trabajadores)