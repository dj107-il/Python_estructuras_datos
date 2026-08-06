tareas = ["estudiar", "ejercicio", "programar", "descansar"]
primera = tareas[0] # "estudiar"
ultima = tareas[-1] # "descansar"
penultima = tareas[-2] # "programar"

print(len(tareas)) # 4
print("programar" in tareas) # True
print(tareas.count("ejercicio")) # 1
print(tareas.index("programar")) # 2