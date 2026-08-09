producto = ("Laptop XPS", 1299.99, "Dell")
nombre, precio, fabricante = producto
print(nombre)      # Laptop XPS
print(precio)      # 1299.99

a, b = 5, 10
a, b = b, a        # swap en una línea
print(a, b)        # 10 5

numeros = (1, 2, 3, 4, 5)
primero, *resto          = numeros  # resto=[2,3,4,5]
primero, *medio, ultimo  = numeros  # medio=[2,3,4]
*iniciales, ultimo       = numeros  # iniciales=[1,2,3,4]
print(primero, resto)      # 1 [2, 3, 4, 5]
print(primero, medio, ultimo)  # 1 [2, 3, 4] 5