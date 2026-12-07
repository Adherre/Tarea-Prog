"""Números primos y suma de dígitos"""

# Parte A. Lee n y muestra en una línea los primos de 2 a n: un bucle externo recorre los números y, para cada uno,
# se comprueba si es primo como en E4.3.
# Parte B. Lee un entero positivo y muestra cuántas cifras tiene y cuánto suman, con % y //.



# Parte A: Números primos

n = int(input("Primos hasta: "))

for num in range(2, n + 1):
    primo = True

    for i in range(2, num):
        if num % i == 0:
            primo = False

    if primo:
        print(num, end=" ")

print()

# Parte B: Número de cifras y suma de dígitos

num = int(input("Número entero positivo: "))

original = num
cifras = 0
suma = 0

while num > 0:
    digito = num % 10
    suma = suma + digito
    cifras = cifras + 1
    num = num // 10

print(original, "tiene", cifras, "cifras, que suman", suma)

