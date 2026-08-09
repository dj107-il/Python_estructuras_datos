grupo_a = {"Ana","Carlos","Elena","David"}
grupo_b = {"Carlos","Elena","Fernando"}

comunes     = grupo_a.intersection(grupo_b)  # {'Carlos','Elena'}
todos       = grupo_a.union(grupo_b)
solo_en_a   = grupo_a.difference(grupo_b)    # {'Ana','David'}
exclusivos  = grupo_a.symmetric_difference(grupo_b)

vegetales = {"zanahoria","pepino"}
frutas    = {"manzana","platano"}
print(vegetales.isdisjoint(frutas))  # True — sin elementos comunes

# Encadenamiento
resultado = grupo_a.intersection(grupo_b).difference({"Elena"})
# → {'Carlos'}