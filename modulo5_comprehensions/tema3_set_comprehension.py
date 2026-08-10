# Eliminar duplicados con transformación
numeros = [1,2,2,3,4,3,5,5,1]
unicos  = {n for n in numeros}  # {1,2,3,4,5}

# Iniciales únicas
palabras   = ["manzana","banana","mango","mora","naranja"]
iniciales  = {p[0] for p in palabras}  # {'m','b','n'}

# Vocales únicas en un texto
texto  = "python es un lenguaje versátil"
vocales = {l for l in texto.lower() if l in "aeiou"}

# Filtro: cuadrados de pares únicos
pares_cuad = {n**2 for n in range(10) if n%2==0}
# {0, 4, 16, 36, 64}

print(unicos)      # {1, 2, 3, 4, 5}
print(iniciales)   # {'m', 'b', 'n'}
print(vocales)     # {'a', 'e', 'i', 'o', 'u'}
print(pares_cuad)  # {0, 4, 16, 36, 64}