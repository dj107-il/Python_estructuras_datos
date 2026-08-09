colores = {"rojo","verde","azul","rojo"}
print(colores)  # {'verde','azul','rojo'} — sin "rojo" duplicado

numeros = set([1, 2, 3, 2, 1])
print(numeros)  # {1, 2, 3}

# Búsqueda eficiente
frutas = {"manzana","naranja","plátano"}
print("manzana" in frutas)  # True — O(1)

# Conjunto vacío
vacio = set()
print(type({}))   # <class 'dict'>   — NO es un set
print(type(set())) # <class 'set'>   — correcto