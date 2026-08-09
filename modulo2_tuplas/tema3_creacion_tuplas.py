numeros  = (1, 2, 3, 4, 5)
coords   = 10, 20, 30          # también es tupla
vacia    = ()
singleton = (42,)              # coma obligatoria

desde_lista = tuple([1, 2, 3])
desde_str   = tuple("Python")  # ('P','y','t','h','o','n')
desde_rango = tuple(range(5))  # (0, 1, 2, 3, 4)

print(type((42)))   # <class 'int'>   — SIN coma
print(type((42,)))  # <class 'tuple'> — CON coma