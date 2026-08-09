califs = {"Mates":85, "Historia":72, "Ciencias":90}

for asig, nota in califs.items():
    print(f"{asig}: {nota}")

# Orden alfabético de claves
for asig in sorted(califs):
    print(f"{asig}: {califs[asig]}")

# Iteración segura: eliminar mientras recorres
d = {"a":1, "b":2, "c":3}
for k in list(d.keys()):
    if k == "b": del d[k]   # OK — iterando copia
print(d)  # {"a":1, "c":3}