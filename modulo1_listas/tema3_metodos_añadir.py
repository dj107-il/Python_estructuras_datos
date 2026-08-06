tareas = ["estudiar", "ejercicio"] 
tareas.append("programar")  # Añade "programar" al final de la lista
tareas.insert(0, "llamar medico") # inserta al inicio
tareas.extend(["lavar ropa", "cocinar"]) # añade varios elementos al final de la lista

#append vs extend - diferencias importantes
a = [1, 2, 3]
a.append([4, 5]) # ➡️ [1, 2, 3, [4, 5]] ⬅️ lista anidada
print(a)
a = [1, 2, 3]
a.extend([4, 5]) # ➡️ [1, 2, 3, 4, 5] ⬅️ elemenntos sueltos
print(a)

print("\ntareas:", tareas)