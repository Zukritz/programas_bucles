#conteo de numeros 
n = int(input("Cantidad de numeros a ingresar: "))
mayores = 0
menores = 0
iguales = 0
for i in range(n):
    num = int(input("Numero: "))
    if num > 0:
        mayores += 1
    elif num < 0:
        menores += 1
    else:
        iguales += 1
print("Mayores que cero:", mayores)
print("Menores que cero:", menores)
print("Iguales a cero:", iguales)