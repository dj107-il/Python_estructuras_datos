califs = {"Mates": 85, "Historia": 72}
califs.update({"Inglés": 88, "Mates": 87, "Arte": 95})

vendido = califs.pop("Inglés")      # retorna 88
par_final = califs.popitem()        # último par insertado

contador = {}
contador.setdefault("hola", 0)
contador["hola"] += 1               # → {"hola": 1}

materias = ["Mates","Historia","Arte"]
notas = dict.fromkeys(materias, 0)  # → {"Mates":0, ...}

d1 = {"nombre":"Carlos","edad":28}
d2 = {"email":"c@e.com"}
unido = d1 | d2                     # fusión Python 3.9+

print(califs)   # {'Mates': 87, 'Historia': 72, 'Arte': 95}
print(vendido)   # 88
print(par_final) # ('Arte', 95)
print(contador) # {'hola': 1}
print(notas)    # {'Mates': 0, 'Historia': 0, 'Arte': 0}