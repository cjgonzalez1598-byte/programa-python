# =====================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 3 - Inventario
# Nombre: Carlos Gonzalez
# =====================================================

# MATRIZ DE INVENTARIO
# [Codigo, Nombre, Stock Actual, Stock Minimo]

inventario = [
    ["A101", "Teclado", 5, 10],
    ["A102", "Mouse", 12, 10],
    ["A103", "Monitor", 3, 8],
    ["A104", "Impresora", 15, 10],
    ["A105", "Memoria USB", 1, 5]
]

# FUNCION PARA CALCULAR CANTIDAD A PEDIR

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# TITULO DEL REPORTE

print("========================================")
print("REPORTE DE REABASTECIMIENTO")
print("========================================")


# RECORRER MATRIZ

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock Actual:", stock_actual)
    print("Stock Minimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    print("----------------------------------------")
input("Presiona Enter para salir...")