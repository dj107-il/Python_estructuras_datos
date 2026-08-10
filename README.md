# Curso de python

# Descripción del proyecto

Este respositorio contiene los ejercicios, retos y aprendizaje desarrollados durante el curso de python.

A lo largo del proyecto se han trabajado diferentes conceptos fundamentales del lenguaje, aplicándolos mediante ejercicios prácticos y retos.

## Temas aprendidos

- Variables y tipos de datos
- Estructuras condicionales
- Estructuras íterativas
- Listas 
- Tuplas 
- Diccionarios
- Sets
- comprehensions
- Funciones
- Parámetros y argumentos
- Return
- Conjuntos
- Docstrings

### Listas

Estructuras ordenadas y modificables que permiten almacenar y manipular
colecciones de elementos.

### Tuplas

Estructuras ordenadas e inmutables utilizadas para almacenar datos que
no necesitan ser modificados.

### Diccionarios

Estructuras que almacenan información mediante pares clave-valor,
permitiendo acceder y organizar los datos de manera eficiente.

### Conjuntos

Colecciones de elementos únicos que permiten realizar operaciones como
unión, intersección y diferencia.

### Comprehensions

Técnicas que permiten crear listas, diccionarios y conjuntos de forma
más compacta utilizando expresiones y condiciones.

## Evidencia de retos resueltos

En cada módulo se estudiaron los conceptos presentados en el recurso
educativo y posteriormente se desarrolló el reto correspondiente,
aplicando los conocimientos adquiridos.

### Módulo 1 - Listas

Se trabajó con listas en Python, aplicando operaciones de creación,
acceso, modificación, recorrido y manipulación de sus elementos.

**Reto:** Gestión de inventario.
Construye un sistema de inventario usando listas anidadas que gestione productos, precios y stock.

1. Define inventario como lista de sublistas [ nombre, cantidad, precio ]
2. Implementa actualizar_precio() para modificar el precio de un producto
3. Implementa registrar_venta() descontando stock si hay suficiente
4. Implementa añadir_producto() añadiendo o actualizando el stock
5. Implementa mostrar_inventario() e imprime el estado final

**Solución:**

La solución se desarrolló utilizando una lista anidada para almacenar
la información de los productos del inventario. Cada producto se
representó mediante una sublista que contiene su nombre, cantidad
disponible y precio.

Se implementaron funciones para actualizar el precio de un producto,
registrar ventas descontando unidades del stock cuando existe
disponibilidad, añadir nuevos productos o actualizar el stock de
productos existentes y mostrar el estado final del inventario.

De esta manera, el reto permitió aplicar listas anidadas, recorridos,
condicionales, búsqueda de elementos y modificación de datos.

**Resultado de ejecución:**

![Evidencia del reto de listas](./images/reto1_listas.png)

---

### Módulo 2 - Tuplas

Se trabajó con tuplas y sus características, especialmente su
inmutabilidad, acceso a elementos y técnicas de desempaquetado.

**Reto:** Sistema de películas.
Construye un catálogo de películas usando tuplas inmutables, desempaquetado y técnicas de acceso del módulo.

1. Define catalogo como tupla de tuplas ( titulo, director, año, puntuacion )
2. Desempaqueta cada película en un bucle e imprime su información
3. Usa el operador * para separar la primera película del resto
4. Implementa buscar_por_director() que devuelva tupla de coincidencias
5. Implementa obtener_estadisticas() retornando (min, max, promedio)
6. Desempaqueta el retorno de obtener_estadisticas() e imprime los tres valores

**Solución:**

La solución utiliza una tupla de tuplas para construir un catálogo
de películas. Cada película contiene su título, director, año de
estreno y puntuación.

Las películas se recorren mediante un ciclo y sus datos se desempaquetan
en variables individuales para facilitar su utilización. También se
utiliza el operador `*` para separar la primera película del resto
del catálogo.

Se implementó una función para buscar películas según el director,
devolviendo una tupla con las coincidencias. Además, se creó una
función para obtener estadísticas de las puntuaciones, calculando el
valor mínimo, máximo y promedio.

Finalmente, los valores retornados por la función de estadísticas
son desempaquetados para mostrar cada resultado por separado.

**Resultado de ejecución:**

![Evidencia del reto2 del modulo de tuplas](./images/reto2_tuplas.png)

---

### Módulo 3 - Diccionarios

Se trabajó con diccionarios, incluyendo creación, acceso, modificación,
recorrido mediante `items()`, `keys()` y `values()`, y procesamiento de
datos almacenados mediante pares clave-valor.

**Reto:** Análisis de ventas por región.
Analiza un dict anidado de ventas trimestrales: calcula totales, encuentra máximos y genera reportes con porcentajes.

1. Define ventas_por_region como dict anidado { region: { Q1, Q2, Q3, Q4 } }
2. Calcula el total anual de cada región con items() y sum(values())
3. Usa max() con key=lambda para la región con mayores ventas
4. Acumula ventas por trimestre con iteración anidada
5. Genera porcentajes con dict comprehension sobre el gran total
6. Imprime reporte ordenado de mayor a menor con sorted() + items()

**Solución:**

La solución utiliza un diccionario anidado para almacenar las ventas
trimestrales de diferentes regiones. Cada región contiene sus ventas
correspondientes a los cuatro trimestres del año.

Para obtener el total anual de cada región se recorren los datos
utilizando `items()` y se suman los valores de cada trimestre mediante
`values()`.

Posteriormente, se utiliza `max()` junto con `lambda` para identificar
la región que obtuvo el mayor volumen de ventas. También se realiza
una iteración anidada para acumular las ventas correspondientes a cada
trimestre.

Finalmente, se genera un reporte ordenado de mayor a menor utilizando
`sorted()` e `items()`, y se calculan porcentajes mediante
dictionary comprehension tomando como referencia el total general
de ventas.

**Resultado de ejecución:**

![Evidencia del reto de diccionarios](./images/reto3_parte1.png)
![Evidencia del reto de diccionarios](./images/reto3_parte2.png)

---

### Módulo 4 - Conjuntos

Se trabajó con conjuntos (`set`) y sus principales operaciones,
incluyendo unión, intersección, diferencia, diferencia simétrica
y comprobación de subconjuntos.

**Reto:** Tiendas y recomendaciones de películas.
Combina análisis de catálogos de tres tiendas con métodos set y recomendaciones de películas con operadores matemáticos.

1. Define tienda_centro, tienda_norte y tienda_sur como sets de productos
2. Calcula catalogo_completo con union() y productos_comunes con intersection()
3. Usa difference() para exclusivos de cada tienda e isdisjoint() para solapamientos
4. Define usuario1, usuario2, usuario3 como sets de géneros cinematográficos
5. Usa & | - ^ para comunes, universo, exclusivos y diferencias
6. Usa <= para verificar subconjunto e imprime el resumen final integrado

**Solución:**

La solución utiliza tres conjuntos que representan los catálogos de
productos disponibles en las tiendas centro, norte y sur.

Mediante `union()` se obtiene el catálogo completo de productos,
mientras que `intersection()` permite identificar los productos
presentes en las tres tiendas. También se utiliza `difference()` para
determinar los productos exclusivos de cada tienda y `isdisjoint()`
para comprobar si existen elementos compartidos entre conjuntos.

Además, se utilizan conjuntos de géneros cinematográficos asociados
a tres usuarios. Sobre estos conjuntos se aplican los operadores `&`,
`|`, `-` y `^` para obtener géneros comunes, el universo de géneros,
las diferencias y los elementos exclusivos.

Finalmente, se utiliza `<=` para comprobar relaciones de subconjunto
y se presenta un resumen integrado de los resultados obtenidos.

**Resultado de ejecución:**

![Evidencia del reto de conjuntos](./images/reto4_conjuntos.png)

---

### Módulo 5 - Comprehensions

Se trabajó con list comprehension, dictionary comprehension y
set comprehension para generar y filtrar colecciones de datos
de una manera más compacta y expresiva.

**Reto:** Analizador de ventas con las 3 comprehensions.
Usa list, dict y set comprehension sobre un dataset de ventas para calcular totales, generar mapeos, detectar unicidad y filtrar.

1. List comp: calcula valor_total (unidades × precio) por cada producto
2. List comp con filtro: nombres de productos con valor_total > 1000
3. Dict comp: crea producto_info mapeando nombre → {valor, unidades}
4. Dict comp con filtro: ranking_premium (precio > 50), ordenado por valor desc
5. Set comp: categorias_unicas y productos_baratos (precio ≤ 50)
6. Combina las tres: resumen_formateado + gran_total con sum()

**Solución:**

La solución parte de un dataset de ventas que contiene información
sobre productos, unidades vendidas y precios.

Primero se utiliza list comprehension para calcular el valor total
de cada producto multiplicando las unidades por su precio. También se
aplica un filtro para obtener únicamente los productos cuyo valor
total supera 1000.

Después se utiliza dictionary comprehension para crear un mapeo entre
el nombre de cada producto y su información de valor y unidades.
También se genera un ranking de productos premium tomando aquellos
cuyo precio es superior a 50 y organizándolos según su valor total.

Finalmente, se utilizan set comprehension para identificar las
categorías únicas y los productos cuyo precio es menor o igual a 50.
Los resultados obtenidos se combinan para generar un resumen
formateado y calcular el gran total de ventas mediante `sum()`.

**Resultado de ejecución:**

![Evidencia del reto de comprehensions](./images/reto5_comprehensions.png)

## Reflexión final sobre el aprendizaje

El desarrollo de esta actividad me permitió fortalecer mis conocimientos sobre las estructuras de datos en Python y comprender cómo utilizarlas para resolver diferentes problemas de programación.

Durante los módulos estudié y puse en práctica **listas, tuplas, diccionarios, conjuntos y comprehensions**, aprendiendo las características y operaciones principales de cada una. Los retos permitieron aplicar estos conceptos en situaciones prácticas como la gestión de inventarios, catálogos de películas, análisis de ventas y procesamiento de datos.

Además, comprendí la importancia de elegir la estructura de datos adecuada dependiendo del problema que se quiera solucionar. La práctica de estos ejercicios también me ayudó a mejorar mi lógica de programación, la organización del código y mi capacidad para analizar un problema antes de implementar una solución.

En conclusión, esta actividad fue una base importante para continuar aprendiendo Python, ya que no solo permitió conocer la sintaxis de las estructuras de datos, sino también aprender a utilizarlas de manera práctica para construir soluciones funcionales.
