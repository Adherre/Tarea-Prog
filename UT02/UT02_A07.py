"""Triangulo de asteriscos y tablas de multiplicar"""
from UT01.A04.UT02_A05 import numero


# PARTE A: Triangulo de asteriscos

altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    for _ in range(fila): # suma un * por cada altura
        print("*", end="")
    print()


# PARTE B: Tablas de multiplicar

for tabla in range(1, 11):
    print()
    print(f"Tabla del {tabla}")

    for numero in range(1, 11):
        resultado = tabla * numero
        print(f"{tabla:2} x {numero:2} = {resultado:3}")

    print()


