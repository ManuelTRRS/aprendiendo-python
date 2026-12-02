import random

secreto=random.randint(1, 100)
intentos=0

while True:
    intento=int(input("Adivina el numero entre 1 y 100: "))
    intentos+=1
    if intento<secreto:
        print("Demasiado bajo.")
    elif intento>secreto:
        print("Demasiado alto.")
    else:
        print(f"Felicidades! Adivinaste el numero {secreto} en {intentos} intentos.")
        break
