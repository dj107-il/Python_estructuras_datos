# Cuadrados
cuadrados = {n: n**2 for n in range(5)}
# {0:0, 1:1, 2:4, 3:9, 4:16}

# Filtrar stock disponible
stock = {"manzanas":10,"platanos":3,"naranjas":25,"peras":0}
disponibles = {f:c for f,c in stock.items() if c > 0}

# Invertir diccionario
original  = {"a":1, "b":2, "c":3}
invertido = {v:k for k,v in original.items()}  # {1:"a", 2:"b", 3:"c"}

# Desde lista de dicts
estudiantes = [{"id":1,"nombre":"Ana"},{"id":2,"nombre":"Carlos"}]
id_nombre = {e["id"]: e["nombre"] for e in estudiantes}

print(cuadrados)    # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
print(stock)        # {'manzanas': 10, 'platanos': 3, 'naranjas': 25, 'peras': 0}
print(disponibles)   # {'manzanas': 10, 'platanos': 3, 'naranjas': 25}
print(original)     # {'a': 1, 'b': 2, 'c': 3}
print(invertido)    # {1: 'a', 2: 'b', 3: 'c'}
print(estudiantes)  # [{'id': 1, 'nombre': 'Ana'}, {'id': 2, 'nombre': 'Carlos'}]
print(id_nombre)    # {1: 'Ana', 2: 'Carlos'}