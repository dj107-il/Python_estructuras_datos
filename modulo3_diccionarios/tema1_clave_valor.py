contactos = {
    "Ana":    "612345678",
    "Carlos": "698765432"
}
print(contactos["Ana"])                    # 612345678
print(contactos.get("Elena", "No encontrado"))  # No encontrado

# Claves válidas (inmutables)
valido = {"nombre":"Juan", 42:"respuesta", (1,2):"coord"}

# INVÁLIDAS
# invalido = {[1,2]: "x"}  # TypeError: unhashable type: 'list'