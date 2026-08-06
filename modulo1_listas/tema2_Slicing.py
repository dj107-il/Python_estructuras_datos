numeros = [10,20,30,40,50,60,70]

primeros_tres = numeros[0:3]   # [10, 20, 30]
del_1_al_3    = numeros[1:4]   # [20, 30, 40]
hasta_tercero = numeros[:3]    # [10, 20, 30]
desde_tercero = numeros[2:]    # [30, 40, 50, 60, 70]
pares         = numeros[::2]   # [10, 30, 50, 70]
ultimos_tres  = numeros[-3:]   # [50, 60, 70]
invertida     = numeros[::-1]  # [70, 60, 50, 40, 30, 20, 10]

print(primeros_tres)
print(del_1_al_3)
print(hasta_tercero)
print(desde_tercero)
print(pares)
print(ultimos_tres)
print(invertida)