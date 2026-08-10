# Comprehension simple — legible y eficiente
cuadrados = [n**2 for n in range(100)]

# Generador para colecciones grandes — ahorra memoria
gen = (n**2 for n in range(1_000_000))
primero = next(gen)  # solo calcula uno a la vez

# Cuándo usar bucle tradicional — lógica compleja
resultados = []
for item in datos:
    if item["activo"]:
        valor = calcular(item)
        if valor > umbral:
            resultados.append(transformar(valor))
# Esta lógica es más clara en bucle que en comprehension