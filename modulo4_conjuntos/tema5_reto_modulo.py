""" 
Combina análisis de catálogos de tres tiendas con métodos set y recomendaciones de películas con operadores matemáticos.

1. Define tienda_centro, tienda_norte y tienda_sur como sets de productos
2. Calcula catalogo_completo con union() y productos_comunes con intersection()
3. Usa difference() para exclusivos de cada tienda e isdisjoint() para solapamientos
4. Define usuario1, usuario2, usuario3 como sets de géneros cinematográficos
5. Usa & | - ^ para comunes, universo, exclusivos y diferencias
6. Usa <= para verificar subconjunto e imprime el resumen final integrado
"""

# Catálogos de productos de tres tiendas

tienda_centro = {
    "Laptop",
    "Mouse",
    "Teclado",
    "Monitor",
    "Audifonos"
}

tienda_norte = {
    "Laptop",
    "Mouse",
    "Impresora",
    "Monitor",
    "Webcam"
}

tienda_sur = {
    "Mouse",
    "Teclado",
    "Monitor",
    "Camara",
    "Parlantes"
}

# 1. Catálogo completo usando union()

catalogo_completo = (
    tienda_centro
    .union(tienda_norte)
    .union(tienda_sur)
)

# 2. Productos comunes entre las tres tiendas

productos_comunes = (
    tienda_centro
    .intersection(tienda_norte)
    .intersection(tienda_sur)
)

# 3. Productos exclusivos de cada tienda

exclusivos_centro = tienda_centro.difference(
    tienda_norte,
    tienda_sur
)

exclusivos_norte = tienda_norte.difference(
    tienda_centro,
    tienda_sur
)

exclusivos_sur = tienda_sur.difference(
    tienda_centro,
    tienda_norte
)

# Verificar si las tiendas no tienen productos en común

centro_norte_sin_solapamiento = tienda_centro.isdisjoint(tienda_norte)
centro_sur_sin_solapamiento = tienda_centro.isdisjoint(tienda_sur)
norte_sur_sin_solapamiento = tienda_norte.isdisjoint(tienda_sur)

# Géneros cinematográficos de los usuarios

usuario1 = {
    "Acción",
    "Ciencia ficción",
    "Aventura",
    "Comedia"
}

usuario2 = {
    "Acción",
    "Drama",
    "Ciencia ficción",
    "Terror"
}

usuario3 = {
    "Comedia",
    "Aventura",
    "Drama",
    "Romance"
}

# 4. Géneros comunes entre los usuarios

generos_comunes = usuario1 & usuario2 & usuario3

# 5. Universo de géneros

todos_los_generos = usuario1 | usuario2 | usuario3

# Géneros exclusivos de usuario1 respecto a usuario2

generos_exclusivos_usuario1 = usuario1 - usuario2

# Diferencias simétricas entre usuario1 y usuario2

diferencias_usuario1_usuario2 = usuario1 ^ usuario2

# 6. Verificar subconjuntos

usuario1_es_subconjunto = usuario1 <= todos_los_generos
usuario2_es_subconjunto = usuario2 <= todos_los_generos
usuario3_es_subconjunto = usuario3 <= todos_los_generos

# Resumen final

print("=== CATÁLOGO DE TIENDAS ===")

print(f"\nCatálogo completo:")
print(catalogo_completo)

print(f"\nProductos comunes:")
print(productos_comunes)

print(f"\nExclusivos tienda centro:")
print(exclusivos_centro)

print(f"\nExclusivos tienda norte:")
print(exclusivos_norte)

print(f"\nExclusivos tienda sur:")
print(exclusivos_sur)

print("\n=== SOLAPAMIENTO ENTRE TIENDAS ===")

print(f"Centro y Norte sin productos comunes: {centro_norte_sin_solapamiento}")
print(f"Centro y Sur sin productos comunes: {centro_sur_sin_solapamiento}")
print(f"Norte y Sur sin productos comunes: {norte_sur_sin_solapamiento}")

print("\n=== RECOMENDACIONES DE PELÍCULAS ===")

print(f"\nGéneros comunes:")
print(generos_comunes)

print(f"\nTodos los géneros:")
print(todos_los_generos)

print(f"\nGéneros exclusivos de Usuario 1 respecto a Usuario 2:")
print(generos_exclusivos_usuario1)

print(f"\nDiferencias entre Usuario 1 y Usuario 2:")
print(diferencias_usuario1_usuario2)

print("\n=== SUBCONJUNTOS ===")

print(f"Usuario 1 es subconjunto del universo: {usuario1_es_subconjunto}")
print(f"Usuario 2 es subconjunto del universo: {usuario2_es_subconjunto}")
print(f"Usuario 3 es subconjunto del universo: {usuario3_es_subconjunto}")