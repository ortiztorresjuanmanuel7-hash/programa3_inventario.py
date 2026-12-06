"""Universidad Nacional Abierta y a Distancia - UNAD
Escuela de Ciencias Básicas Tecnología e Ingeniería ECBTI
Curso: Fundamentos de Programación - Código: 213022
Estudiante: Juan Manuel Ortiz Torres
Actividad: Fase 5 - Evaluación Final POA - Problema 3
Descripción: Sistema de control de inventario y cálculo de reabastecimiento"""

# ========================
# FUNCIÓN: Calcular cantidad a pedir
# ========================
def calcular_pedido(stock_actual, stock_minimo):
    """
    Determina cuántas unidades se deben solicitar de un artículo.
    Recibe: stock_actual y stock_minimo
    Devuelve: cantidad a pedir (0 si no se necesita reabastecer)
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ========================
# PROGRAMA PRINCIPAL
# ========================
def main():
    print("=" * 60)
    print("       SISTEMA DE CONTROL DE INVENTARIO")
    print("=" * 60)
    
    # Matriz con los datos de inventario
    # Formato: [Código, Nombre, Stock actual, Stock mínimo]
    inventario = [
        ["ART-001", "Cuaderno universitario", 25, 30],
        ["ART-002", "Lápiz HB", 60, 50],
        ["ART-003", "Borrador de nata", 12, 20],
        ["ART-004", "Resaltador amarillo", 45, 40],
        ["ART-005", "Regla transparente 30cm", 8, 15]
    ]
    
    # Mostrar inventario completo
    print("\n📋 INVENTARIO REGISTRADO:")
    print(f"{'Código':<10} {'Artículo':<30} {'Actual':>8} {'Mínimo':>8}")
    print("-" * 60)
    for articulo in inventario:
        print(f"{articulo[0]:<10} {articulo[1]:<30} {articulo[2]:>8} {articulo[3]:>8}")
    
    # Calcular y mostrar reporte de reabastecimiento
    print("\n🛒 REPORTE DE REABASTECIMIENTO:")
    print(f"{'Artículo':<30} {'Cantidad a pedir':>16}")
    print("-" * 50)
    
    for articulo in inventario:
        nombre = articulo[1]
        actual = articulo[2]
        minimo = articulo[3]
        cantidad_pedir = calcular_pedido(actual, minimo)
        print(f"{nombre:<30} {cantidad_pedir:>16}")
    
    print("\n Proceso finalizado correctamente.")


# Ejecutar el programa
if __name__ == "__main__":
    main()