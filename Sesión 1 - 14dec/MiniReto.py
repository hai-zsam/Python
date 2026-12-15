import random
secreto = random.randint(1, 20)

print("Intenta adivinar el número secreto entre 1 y 20.")
while True:
    intento = int(input("Ingrese su intento: "))
    if intento < secreto:
        print("Incorrecto. Pista: El número secreto es mayor.")
    elif intento > secreto:
        print("Incorrecto. Pista: El número secreto es menor.")
    else:
        print("¡Felicidades! Has adivinado el número secreto.")
        break