#Adivinar numero
import random
secreto = random.randint(1, 100)
while True:
    intento = int(input("Adivina el numero entre 1 y 100: "))
    if intento < secreto:
        print("Demasiado bajo")
    elif intento > secreto:
        print("Demasiado alto")
    else:
        print("¡Felicidades! Adivinaste el numero:", secreto)
        break
print("Fin del juego. el numero secreto era:", secreto)