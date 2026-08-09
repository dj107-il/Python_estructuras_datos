colores = dict(rojo="#FF0000", verde="#00FF00", azul="#0000FF")

claves  = ["nombre", "edad", "ciudad"]
valores = ["Ana", 28, "Madrid"]
persona = {k: v for k, v in zip(claves, valores)}

# Diccionario anidado
usuario = {
    "nombre": "Miguel", "edad": 30,
    "direccion": {"calle":"Calle Mayor","ciudad":"Madrid"}
}
ciudad = usuario["direccion"]["ciudad"]  # "Madrid"

print(colores)  # {'rojo': '#FF0000', 'verde': '#00FF00', 'azul': '#0000FF'}
print(persona)  # {'nombre': 'Ana', 'edad': 28, 'ciudad': 'Madrid'}
print(usuario)  # {'nombre': 'Miguel', 'edad': 30, 'direccion': {'calle': 'Calle Mayor', 'ciudad': 'Madrid'}}
print(ciudad)   # Madrid