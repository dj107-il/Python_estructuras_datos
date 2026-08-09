datos = ("Python", 3.9, 2023, "Tuplas")
print(datos[0])    # "Python"
print(datos[-1])   # "Tuplas"

nums = (0,1,2,3,4,5,6,7,8,9)
print(nums[2:6])   # (2,3,4,5)
print(nums[::2])   # (0,2,4,6,8)
print(nums[::-1])  # (9,8,7,6,5,4,3,2,1,0)

t = (1, 2, 3, 2, 4, 2, 5)
print(t.count(2))  # 3
print(t.index(3))  # 2