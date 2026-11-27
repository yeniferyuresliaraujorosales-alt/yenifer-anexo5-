"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Yenifer Yuresly Araujo Rosales
Solución Problema 1: Evaluación del nivel de compromiso de sesiones en plataforma digital.
"""


def clasificar_sesion(duracion_seg: int | float, clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión según duración (segundos) y clics.
    Retorna: 'Alto', 'Bajo' o 'Medio'.
    """
    if duracion_seg < 0 or clics < 0:
        raise ValueError("La duración y el número de clics no pueden ser negativos.")

    # Lógica de negocio solicitada
    if duracion_seg > 180 and clics > 8:
        return "Alto"
    elif duracion_seg < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def procesar_sesiones(matriz_sesiones: list) -> list[dict]:
    """
    Recorre la matriz de sesiones mediante una estructura repetitiva y genera
    una lista de resultados con ID del cliente y clasificación de compromiso.
    """
    resultados = []

    for fila in matriz_sesiones:
        if len(fila) != 3:
            raise ValueError(f"Fila inválida {fila}: se esperan 3 elementos [ID, duración, clics].")

        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        clasificacion = clasificar_sesion(duracion, clics)
        resultados.append({
            "id_cliente": id_cliente,
            "duracion": duracion,
            "clics": clics,
            "compromiso": clasificacion
        })

    return resultados


def mostrar_informe(resultados: list[dict]) -> None:
    """
    Imprime el informe con el ID del cliente y su clasificación final,
    además de un conteo por nivel de compromiso.
    """
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    print("=" * 55)
    print("INFORME DE COMPROMISO DE SESIONES - PLATAFORMA DIGITAL")
    print("=" * 55)
    print(f"{'ID Cliente':<15} {'Duración (s)':<15} {'Clics':<10} {'Compromiso':<12}")
    print("-" * 55)

    for registro in resultados:
        nivel = registro["compromiso"]
        conteo[nivel] += 1
        print(
            f"{str(registro['id_cliente']):<15} "
            f"{str(registro['duracion']):<15} "
            f"{str(registro['clics']):<10} "
            f"{nivel:<12}"
        )

    print("-" * 55)
    print(f"Resumen -> Alto: {conteo['Alto']} | Medio: {conteo['Medio']} | Bajo: {conteo['Bajo']}")
    print("=" * 55)


def main() -> None:
    """Función principal que define los datos de prueba y ejecuta el flujo."""
    # Matriz: [ID del Cliente, Duración de la sesión (segundos), Número de clics]
    sesiones = [
        ["CLI-001", 240, 12],  # Alto (>180s y >8 clics)
        ["CLI-002", 45, 6],    # Bajo (<60s)
        ["CLI-003", 120, 2],   # Bajo (<3 clics)
        ["CLI-004", 150, 5],   # Medio (cumple umbrales mínimos pero no supera ambos altos)
        ["CLI-005", 210, 7],   # Medio (duración > 180s, pero clics <= 8)
        ["CLI-006", 95, 9],    # Medio (clics > 8, pero duración <= 180s)
    ]

    resultados = procesar_sesiones(sesiones)
    mostrar_informe(resultados)


if __name__ == "__main__":
    main()
