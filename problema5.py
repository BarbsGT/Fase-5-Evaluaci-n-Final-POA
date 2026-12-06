"""
===============================================================================
UNAD - Universidad Nacional Abierta y a Distancia
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Programa: Ingeniería de Sistemas
Curso: Fundamentos de Programación (Código: 213022)
Fase 5 - Evaluación Final POA

Problema 5: Horas semanales por recurso
===============================================================================
Descripción:
Programa que procesa una matriz con el registro de horas trabajadas por 4 recursos
durante la semana (Lunes a Viernes). Calcula el total de horas semanales trabajadas
por cada persona y clasifica la jornada laboral en:
  - "Sobretiempo" (si el total de horas semanales es mayor a 40 horas).
  - "Horario estándar" (si el total de horas no excede las 40 horas).

Entrada:
Matriz con el formato [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes].

Salida:
Nombre del recurso, total de horas semanales trabajadas y clasificación de la jornada.
===============================================================================
"""


def calcular_y_clasificar_jornada(matriz_recursos):
    """
    Función que recorre la matriz de recursos, calcula el total de horas semanales
    trabajadas por cada uno y determina la clasificación de su jornada laboral.

    Parámetros:
        matriz_recursos (list): Matriz de 4x6 con formato:
            [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        list: Lista de diccionarios con los resultados procesados por recurso.
    """
    resultados = []

    for fila in matriz_recursos:
        nombre = fila[0]
        horas_diarias = fila[1:]
        total_horas = sum(horas_diarias)

        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        resultados.append(
            {
                "nombre": nombre,
                "total_horas": total_horas,
                "clasificacion": clasificacion,
            }
        )

    return resultados


def mostrar_informe(resultados):
    """Imprime en pantalla el informe final por cada recurso."""
    print("=" * 65)
    print("       INFORME DE HORAS SEMANALES Y CLASIFICACIÓN DE JORNADA")
    print("=" * 65)
    print(f"{'Recurso / Empleado':<25} | {'Total Horas':<15} | {'Clasificación':<18}")
    print("-" * 65)

    for item in resultados:
        print(
            f"{item['nombre']:<25} | {item['total_horas']:<15.1f} | {item['clasificacion']:<18}"
        )

    print("=" * 65)


def main():
    """Define la matriz de entrada, procesa los datos y presenta el informe."""
    matriz_recursos = [
        ["Carlos Mendoza", 8.0, 9.0, 8.5, 9.0, 8.0],  # Total: 42.5
        ["Ana María Gómez", 8.0, 8.0, 7.5, 8.0, 8.0],  # Total: 39.5
        ["Juan Pablo Rodríguez", 9.0, 9.5, 9.0, 8.5, 9.0],  # Total: 45.0
        ["Laura Sofia Torres", 8.0, 8.0, 8.0, 8.0, 8.0],  # Total: 40.0
    ]

    resultados = calcular_y_clasificar_jornada(matriz_recursos)
    mostrar_informe(resultados)


if __name__ == "__main__":
    main()
