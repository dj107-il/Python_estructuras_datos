""" 
Construye un catálogo de películas usando tuplas inmutables, desempaquetado y técnicas de acceso del módulo.

1. Define catalogo como tupla de tuplas ( titulo, director, año, puntuacion )
2. Desempaqueta cada película en un bucle e imprime su información
3. Usa el operador * para separar la primera película del resto
4. Implementa buscar_por_director() que devuelva tupla de coincidencias
5. Implementa obtener_estadisticas() retornando (min, max, promedio)
6. Desempaqueta el retorno de obtener_estadisticas() e imprime los tres valores
"""

# Catálogo de películas usando tuplas

catalogo = (
    ("El Padrino", "Francis Ford Coppola", 1972, 9.2),
    ("Pulp Fiction", "Quentin Tarantino", 1994, 8.9),
    ("Interestelar", "Christopher Nolan", 2014, 8.7),
    ("El Caballero de la Noche", "Christopher Nolan", 2008, 9.0),
    ("Parásitos", "Bong Joon-ho", 2019, 8.5)
)

# 1. Desempaquetar cada película e imprimir su información

print("=== CATÁLOGO DE PELÍCULAS ===")

for titulo, director, año, puntuacion in catalogo:
    print(f"Título: {titulo}")
    print(f"Director: {director}")
    print(f"Año: {año}")
    print(f"Puntuación: {puntuacion}")
    print()

# 2. Usar * para separar la primera película del resto

primera_pelicula, *resto_catalogo = catalogo

print("=== PRIMERA PELÍCULA ===")
print(primera_pelicula)

print("\n=== RESTO DEL CATÁLOGO ===")
print(resto_catalogo)

# 3. Buscar películas por director

def buscar_por_director(catalogo, director_buscado):
    """
    Busca películas de un director y devuelve una tupla
    con todas las coincidencias.
    """
    coincidencias = tuple(
        pelicula
        for pelicula in catalogo
        if pelicula[1].lower() == director_buscado.lower()
    )

    return coincidencias

peliculas_nolan = buscar_por_director(catalogo, "Christopher Nolan")

print("\n=== PELÍCULAS DE CHRISTOPHER NOLAN ===")
for pelicula in peliculas_nolan:
    print(pelicula)

# 4. Obtener estadísticas de puntuaciones

def obtener_estadisticas(catalogo):
    """
    Retorna la puntuación mínima, máxima y promedio
    de las películas del catálogo.
    """
    puntuaciones = tuple(pelicula[3] for pelicula in catalogo)

    minimo = min(puntuaciones)
    maximo = max(puntuaciones)
    promedio = sum(puntuaciones) / len(puntuaciones)

    return minimo, maximo, promedio

# 5. Desempaquetar el retorno de obtener_estadisticas()

minimo, maximo, promedio = obtener_estadisticas(catalogo)

print("\n=== ESTADÍSTICAS ===")
print(f"Puntuación mínima: {minimo}")
print(f"Puntuación máxima: {maximo}")
print(f"Puntuación promedio: {promedio:.2f}")