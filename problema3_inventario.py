# ==============================================================================
# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA (Problema 3)
# Estudiante: Juan José Paredes Meneses
# Grupo: 213022_582
# Programa: Ingeniería de Sistemas - UNAD (CCAV San Juan de Pasto)
# ==============================================================================


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a reabastecer de un artículo.
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual)
    - Si stock_actual >= stock_minimo: retorna 0
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def generar_informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("=" * 68)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO - PROBLEMA 3")
    print("=" * 68)
    print(f"{'Código':<10} {'Artículo':<28} {'Actual':<8} {'Mínimo':<8} {'A pedir':<8}")
    print("-" * 68)

    total_unidades_pedir = 0

    # Estructura de repetición para recorrer cada fila de la matriz
    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Llamada a la función que aplica la lógica de negocio
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad_pedir

        print(f"{codigo:<10} {nombre:<28} {stock_actual:<8} {stock_minimo:<8} {cantidad_pedir:<8}")

    print("-" * 68)
    print(f"Total de artículos evaluados : {len(matriz_inventario)}")
    print(f"Total unidades a solicitar   : {total_unidades_pedir}")
    print("=" * 68)


if __name__ == "__main__":
    # Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado mecánico USB", 12, 20],
        ["ART-02", "Mouse óptico inalámbrico", 35, 25],
        ["ART-03", "Monitor LED 24 pulgadas", 6, 15],
        ["ART-04", "Cable HDMI 2 metros", 18, 18],
        ["ART-05", "Disco SSD 512 GB", 9, 15],
        ["ART-06", "Memoria RAM DDR4 16 GB", 22, 10],
    ]

    generar_informe_reabastecimiento(inventario)
