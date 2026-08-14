#Vocales / No vocales
while True:
    letra = input("Ingresa letra (espacio termina): ")
    if letra == " ":
        break
    letra = letra.lower()
    if letra in "aeiou":
        print("Es una vocal")
    else:
        print("No es una vocal")
print("Fin del programa")