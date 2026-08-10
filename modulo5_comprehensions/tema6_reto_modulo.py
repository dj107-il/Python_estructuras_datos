""" 
Usa list, dict y set comprehension sobre un dataset de ventas para calcular totales, generar mapeos, detectar unicidad y filtrar.

1. List comp: calcula valor_total (unidades × precio) por cada producto
2. List comp con filtro: nombres de productos con valor_total > 1000
3. Dict comp: crea producto_info mapeando nombre → {valor, unidades}
4. Dict comp con filtro: ranking_premium (precio > 50), ordenado por valor desc
5. Set comp: categorias_unicas y productos_baratos (precio ≤ 50)
6. Combina las tres: resumen_formateado + gran_total con sum()
"""

# Dataset de ventas
ventas = [
    {
        "nombre": "Laptop",
        "categoria": "Tecnología",
        "unidades": 10,
        "precio": 120
    },
    {
        "nombre": "Mouse",
        "categoria": "Accesorios",
        "unidades": 25,
        "precio": 35
    },
    {
        "nombre": "Teclado",
        "categoria": "Accesorios",
        "unidades": 15,
        "precio": 60
    },
    {
        "nombre": "Monitor",
        "categoria": "Tecnología",
        "unidades": 8,
        "precio": 180
    },
    {
        "nombre": "Audífonos",
        "categoria": "Audio",
        "unidades": 20,
        "precio": 45
    },
    {
        "nombre": "Tablet",
        "categoria": "Tecnología",
        "unidades": 12,
        "precio": 150
    }
]

# 1. List comprehension:
# Calcula el valor total de cada producto

valores_totales = [
    venta["unidades"] * venta["precio"]
    for venta in ventas
]

print("=== VALORES TOTALES ===")
print(valores_totales)

# 2. List comprehension con filtro:
# Productos cuyo valor total supera los $1000

productos_mayores_1000 = [
    venta["nombre"]
    for venta in ventas
    if venta["unidades"] * venta["precio"] > 1000
]

print("\n=== PRODUCTOS CON VALOR TOTAL > $1000 ===")
print(productos_mayores_1000)

# 3. Dict comprehension:
# nombre → {valor, unidades}

producto_info = {
    venta["nombre"]: {
        "valor": venta["unidades"] * venta["precio"],
        "unidades": venta["unidades"]
    }
    for venta in ventas
}

print("\n=== INFORMACIÓN DE PRODUCTOS ===")
for producto, informacion in producto_info.items():
    print(f"{producto}: {informacion}")

# 4. Dict comprehension con filtro:
# Productos con precio superior a $50

ranking_premium = {
    venta["nombre"]: venta["unidades"] * venta["precio"]
    for venta in ventas
    if venta["precio"] > 50
}

# Ordenar de mayor a menor valor

ranking_premium = dict(
    sorted(
        ranking_premium.items(),
        key=lambda item: item[1],
        reverse=True
    )
)

print("\n=== RANKING PREMIUM ===")

for producto, valor in ranking_premium.items():
    print(f"{producto}: ${valor:,.0f}")

# 5. Set comprehension:
# Categorías únicas

categorias_unicas = {
    venta["categoria"]
    for venta in ventas
}

# Productos baratos: precio <= 50

productos_baratos = {
    venta["nombre"]
    for venta in ventas
    if venta["precio"] <= 50
}

print("\n=== CATEGORÍAS ÚNICAS ===")
print(categorias_unicas)

print("\n=== PRODUCTOS BARATOS ===")
print(productos_baratos)

# 6. Combinar las tres comprehensions
# Crear resumen formateado

resumen_formateado = [
    f"{venta['nombre']}: "
    f"{venta['unidades']} unidades × "
    f"${venta['precio']} = "
    f"${venta['unidades'] * venta['precio']:,.0f}"
    for venta in ventas
]

# Gran total de ventas

gran_total = sum(
    venta["unidades"] * venta["precio"]
    for venta in ventas
)

print("\n=== RESUMEN DE VENTAS ===")

for resumen in resumen_formateado:
    print(resumen)

print(f"\nGran total: ${gran_total:,.0f}")