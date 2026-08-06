colores = ["rojo", "verde", "azul", "verde"]
colores.remove("verde")  # → ["rojo", "azul", "verde"]

nums = [10, 20, 30, 40]
ultimo  = nums.pop()   # retorna 40 → nums = [10, 20, 30]
segundo = nums.pop(1)  # retorna 20 → nums = [10, 30]

mi_lista = [1, 2, 3, 4]
lista_original = mi_lista.copy()  # → [1, 2, 3, 4]
mi_lista.clear()         # → []

print("Colores: ", colores)
print("Números: ", nums)
print("Último: ", ultimo)
print("Segundo: ", segundo)
print("Lista original: ", lista_original)
print("Mi lista eliminada: ", mi_lista)