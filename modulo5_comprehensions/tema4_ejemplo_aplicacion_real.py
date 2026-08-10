ventas = [
    {"producto":"laptop",  "unidades":20, "precio":800},
    {"producto":"teclado", "unidades":50, "precio":25},
    {"producto":"mouse",   "unidades":30, "precio":15},
    {"producto":"monitor", "unidades":10, "precio":200}
]
# List comp: valor total por producto
valor_por_producto = [i["unidades"]*i["precio"] for i in ventas]
# [16000, 1250, 450, 2000]

# List comp con filtro: alto valor
alto_valor = [i["producto"] for i in ventas
              if i["unidades"]*i["precio"] > 1000]
# ['laptop','teclado','monitor']

# Dict comp: nombre → valor total
resumen = {i["producto"]: i["unidades"]*i["precio"] for i in ventas}

# Gran total
gran_total = sum(valor_por_producto)  # 19700

print(valor_por_producto)  # [16000, 1250, 450, 2000]
print(alto_valor)          # ['laptop', 'teclado', 'monitor']
print(resumen)              # {'laptop': 16000, 'teclado': 1250, 'mouse': 450, 'monitor': 2000}
print(gran_total)           # 19700