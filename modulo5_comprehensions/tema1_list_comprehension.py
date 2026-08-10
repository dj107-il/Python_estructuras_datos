# Bucle tradicional
cuadrados = []
for n in range(10):
    cuadrados.append(n**2)

# List comprehension — equivalente más conciso
cuadrados = [n**2 for n in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Con filtro
pares = [n for n in range(10) if n%2 == 0]
# [0, 2, 4, 6, 8]

# Transformación + extracción
celsius = [0, 10, 20, 30, 40]
fahr = [(9/5)*t + 32 for t in celsius]

usuarios = [{"nombre":"Ana","edad":28},{"nombre":"Carlos","edad":35}]
nombres = [u["nombre"] for u in usuarios]  # ['Ana','Carlos']

print(cuadrados)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
print(pares)      # [0, 2, 4, 6, 8]
print(fahr)       # [32.0, 50.0, 68.0, 86.0, 104.0]
print(nombres)     # ['Ana', 'Carlos']