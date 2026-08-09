precios = {"laptop":899, "tablet":349}

# Aplicar descuento del 10%
rebaja = {p: round(v*0.9, 2) for p,v in precios.items()}

# Filtrar productos disponibles
stock = {"manzanas":10, "peras":0, "naranjas":25}
disponibles = {f:c for f,c in stock.items() if c > 0}

# Invertir clave-valor
original  = {"a":1, "b":2, "c":3}
invertido = {v:k for k,v in original.items()}

# Porcentaje del total
gran_total = sum(precios.values())
pct = {p: round(v/gran_total*100,1) for p,v in precios.items()}

print(precios)      # {'laptop': 899, 'tablet': 349}
print(rebaja)       # {'laptop': 809.1, 'tablet': 314.1}
print(stock)        # {'manzanas': 10, 'peras': 0, 'naranjas': 25}
print(disponibles)   # {'manzanas': 10, 'naranjas': 25}
print(original)     # {'a': 1, 'b': 2, 'c
print(invertido)    # {1: 'a', 2: 'b', 3: 'c'}
print(gran_total)   # 1248