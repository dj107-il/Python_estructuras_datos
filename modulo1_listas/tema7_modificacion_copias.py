# Problema de referencia compartida
a = [1, 2, 3]
b = a        # misma referencia
b[0] = 100
print(a)     # [100, 2, 3] — ¡a también cambió!

# Solución: copy()
a = [1, 2, 3]
b = a.copy()
b[0] = 100
print(a)     # [1, 2, 3] — intacta

# Listas anidadas → deepcopy
import copy
anidada = [[1, 2], [3, 4]]
deep = copy.deepcopy(anidada)
deep[0][0] = 99
print(anidada) # [[1, 2], [3, 4]] — intacta