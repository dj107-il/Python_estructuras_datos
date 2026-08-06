nums = [3, 1, 4, 2]
print("Original:", nums)  # [3, 1, 4, 2]
nums.sort()              # [1, 2, 3, 4] — modifica la original
nums.sort(reverse=True)  # [4, 3, 2, 1]
print("Ordenado (desc):", nums)

letras = ["c", "a", "b"]
print("Letras originales:", letras)
letras.reverse()         # ["b", "a", "c"]
print("Letras invertidas:", letras)

original = [3, 1, 4, 2]
nueva = sorted(original) # nueva = [1, 2, 3, 4]
print("Original:", original)          # [3, 1, 4, 2] — sin cambios
print("Nueva:", nueva)                # [1, 2, 3, 4]