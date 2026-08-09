tecnologias = {"Python","JavaScript","SQL"}
tecnologias.add("Java")
tecnologias.update(["Go","Rust"])

frutas = {"manzana","naranja","platano"}
frutas.remove("naranja")    # OK
frutas.discard("kiwi")      # silencioso — kiwi no existe
elem = frutas.pop()         # aleatorio
frutas.clear()              # set()

# issubset / issuperset
pares = {2,4,6,8}
nums  = {1,2,3,4,5,6,7,8,9}
print(pares.issubset(nums))   # True
print(nums.issuperset(pares)) # True