datos = ("Juan","Pérez",35,"Madrid","Ingeniero")
nombre, _, edad, _, prof = datos
print(f"{nombre}, {edad}, {prof}")

estudiantes = [("Ana",22,9.5),("Carlos",20,8.7)]
for nombre, edad, nota in estudiantes:
    print(f"{nombre}: {nota}")

def estadisticas(nums):
    return min(nums), max(nums), sum(nums)/len(nums)

minima, maxima, promedio = estadisticas([4,7,2,9,5])
print(f"min={minima} max={maxima} avg={promedio:.2f}")