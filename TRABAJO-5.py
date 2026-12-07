# ==============================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (Código: 213022)
# Actividad: Fase 5 - Evaluación Final POA (Problema 3: Control de Inventario)
# Autor: Wilder Farley Muñetón Galeano
# ==============================================================================


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta de unidades a pedir para un artículo.

    Parámetros:
        stock_actual (int): Cantidad disponible actualmente en bodega.
        stock_minimo (int): Cantidad mínima requerida para operar.

    Retorna:
        int: Cantidad exacta a solicitar (0 si no requiere reabastecimiento).
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir


def generar_informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario, calcula el pedido de cada artículo
    y muestra en pantalla el informe de reabastecimiento.
    """
    print("=" * 68)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO (PROBLEMA 3)")
    print("=" * 68)
    print(f"{'Artículo':<30} | {'Actual':>6} | {'Mínimo':>6} | {'Cant. a Pedir':>14}")
    print("-" * 68)

    total_unidades_pedir = 0

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad_pedir

        print(f"{nombre:<30} | {stock_actual:>6} | {stock_minimo:>6} | {cantidad_pedir:>10} und.")

    print("-" * 68)
    print(f"Total general de unidades a solicitar: {total_unidades_pedir} unidades")
    print("=" * 68)


def main():
    # Matriz de inventario:
    # Formato por fila: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Óptico Inalámbrico", 35, 25],
        ["ART-003", "Monitor LED 24 Pulgadas", 8, 15],
        ["ART-004", "Cable HDMI 2.0 (2m)", 40, 40],
        ["ART-005", "Disco SSD 512 GB", 5, 18],
        ["ART-006", "Memoria RAM DDR4 16 GB", 22, 15]
    ]

    generar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()