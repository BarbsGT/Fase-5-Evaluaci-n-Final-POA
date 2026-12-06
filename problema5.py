"""
===============================================================================
UNAD - Universidad Nacional Abierta y a Distancia
Escuela de Ciencias Basicas, Tecnologia e Ingenieria (ECBTI)
Programa: Ingenieria de Sistemas
Curso: Fundamentos de Programacion (Codigo: 213022)
Fase 5 - Evaluacion Final POA

Problema 5: Horas semanales por recurso
===============================================================================
Descripcion:
Programa que procesa una matriz con el registro de horas trabajadas por 4 recursos
durante la semana (Lunes a Viernes). Calcula el total de horas semanales trabajadas
por cada persona y clasifica la jornada laboral en:
  - "Sobretiempo" (si el total de horas semanales es mayor a 40 horas).
  - "Horario estandar" (si el total de horas no excede las 40 horas).
===============================================================================
"""


def calcular_y_clasificar_jornada(matriz_recursos):
    """
    Funcion que recorre la matriz de recursos, calcula el total de horas semanales
    trabajadas por cada uno y determina la clasificacion de su jornada laboral.

    Parametros:
        matriz_recursos (list): Matriz de 4x6 con formato:
            [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]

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
            clasificacion = "Horario estandar"

        resultados.append(
            {
                "nombre": nombre,
                "total_horas": total_horas,
                "clasificacion": clasificacion,
            }
        )

    return resultados


def mostrar_informe(resultados):
    """Imprime en pantalla el informe detallado por recurso."""
    print("=" * 65)
    print("       INFORME DE HORAS SEMANALES Y CLASIFICACION DE JORNADA")
    print("=" * 65)
    print(f"{'Recurso / Empleado':<25} | {'Total Horas':<15} | {'Clasificacion':<18}")
    print("-" * 65)

    for item in resultados:
        print(
            f"{item['nombre']:<25} | {item['total_horas']:<15.1f} | {item['clasificacion']:<18}"
        )

    print("=" * 65)


def main():
    matriz_recursos = [
        ["Carlos Mendoza", 8.0, 9.0, 8.5, 9.0, 8.0],
        ["Ana Maria Gomez", 8.0, 8.0, 7.5, 8.0, 8.0],
        ["Juan Pablo Rodriguez", 9.0, 9.5, 9.0, 8.5, 9.0],
        ["Laura Sofia Torres", 8.0, 8.0, 8.0, 8.0, 8.0],
    ]

    resultados = calcular_y_clasificar_jornada(matriz_recursos)
    mostrar_informe(resultados)


if __name__ == "__main__":
    main()
