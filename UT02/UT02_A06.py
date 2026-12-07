"""Adivina el número"""


import random

# Constantes
MAX_INTENTOS = 7

# Generar número secreto
numero_secreto = random.randint(1, 100)

# Variables
intentos = 0
acertado = False

# Inicio del programa
print("He pensado un número del 1 al 100.")

while intentos < MAX_INTENTOS and acertado == False:

    intentos = intentos + 1
    numero = int(input(f"Intento {intentos}: "))

    if numero == numero_secreto:
        acertado = True
        print(f"¡Bingo! Acertaste en {intentos} intentos!")

    elif numero < numero_secreto:
        print("El número secreto es mayor.")

    else:
        print("El número secreto es menor.")

if acertado == False:
    print(f"Has agotado los intentos. El número era {numero_secreto}.")