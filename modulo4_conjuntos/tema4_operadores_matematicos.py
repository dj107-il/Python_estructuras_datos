u1 = {"acción","comedia","ciencia ficción","aventura"}
u2 = {"drama","comedia","romance","documental"}
u3 = {"acción","aventura","fantasía","ciencia ficción"}

comunes_1_3  = u1 & u3   # {'acción','ciencia ficción','aventura'}
todos_1_2    = u1 | u2
solo_u1      = u1 - u2   # excluye lo de u2
excl_2_3     = u2 ^ u3   # en uno pero no en ambos

# Operadores de comparación
print(u3 <= u1)  # False — u3 NO es subconjunto de u1
print({2,4} <= {1,2,3,4,5})  # True