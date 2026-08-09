""" 
Analiza un dict anidado de ventas trimestrales: calcula totales, encuentra máximos y genera reportes con porcentajes.

1. Define ventas_por_region como dict anidado { region: { Q1, Q2, Q3, Q4 } }
2. Calcula el total anual de cada región con items() y sum(values())
3. Usa max() con key=lambda para la región con mayores ventas
4. Acumula ventas por trimestre con iteración anidada
5. Genera un reporte ordenado de ventas por región y trimestreGenera porcentajes con dict comprehension sobre el gran total
6. Imprime reporte ordenado de mayor a menor con sorted() + items()
"""

# Ventas trimestrales por región
ventas_por_region = {
    "Norte": {
        "Q1": 15000,
        "Q2": 18000,
        "Q3": 22000,
        "Q4": 25000
    },
    "Sur": {
        "Q1": 12000,
        "Q2": 16000,
        "Q3": 19000,
        "Q4": 21000
    },
    "Centro": {
        "Q1": 20000,
        "Q2": 23000,
        "Q3": 25000,
        "Q4": 28000
    },
    "Occidente": {
        "Q1": 10000,
        "Q2": 14000,
        "Q3": 17000,
        "Q4": 20000
    }
}

# 1. Calcular el total anual de cada región
totales_por_region = {}

for region, ventas in ventas_por_region.items():
    total = sum(ventas.values())
    totales_por_region[region] = total

# Mostrar totales
print("=== TOTAL ANUAL POR REGIÓN ===")

for region, total in totales_por_region.items():
    print(f"{region}: ${total:,.0f}")

# 2. Encontrar la región con mayores ventas
region_mayores_ventas = max(
    totales_por_region.items(),
    key=lambda item: item[1]
)

print("\n=== REGIÓN CON MAYORES VENTAS ===")
print(
    f"{region_mayores_ventas[0]}: "
    f"${region_mayores_ventas[1]:,.0f}"
)

# 3. Acumular ventas por trimestre
ventas_por_trimestre = {
    "Q1": 0,
    "Q2": 0,
    "Q3": 0,
    "Q4": 0
}

for ventas in ventas_por_region.values():
    for trimestre, cantidad in ventas.items():
        ventas_por_trimestre[trimestre] += cantidad

print("\n=== TOTAL POR TRIMESTRE ===")

for trimestre, total in ventas_por_trimestre.items():
    print(f"{trimestre}: ${total:,.0f}")

# 4. Calcular el gran total
gran_total = sum(totales_por_region.values())

print("\n=== GRAN TOTAL ===")
print(f"${gran_total:,.0f}")

# 5. Generar porcentajes por región usando dict comprehension
porcentajes_por_region = {
    region: (total / gran_total) * 100
    for region, total in totales_por_region.items()
}

# 6. Ordenar regiones de mayor a menor
reporte_ordenado = sorted(
    totales_por_region.items(),
    key=lambda item: item[1],
    reverse=True
)

# 7. Generar reporte final
print("\n=== REPORTE DE VENTAS ===")

for region, total in reporte_ordenado:
    porcentaje = porcentajes_por_region[region]

    print(f"\nRegión: {region}")
    print(f"Total anual: ${total:,.0f}")
    print(f"Participación: {porcentaje:.2f}%")

    print("Ventas por trimestre:")

    for trimestre, cantidad in ventas_por_region[region].items():
        print(f"  {trimestre}: ${cantidad:,.0f}")