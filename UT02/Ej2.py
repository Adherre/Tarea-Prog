pares = 0
impares = 0

numero = int(input("Ingrese un numero (0 para terminar): "))

while numero != 0:
    if numero % 2 == 0:
        print("El número es par")
        pares += 1
    else:
        print("El numero es impar")
        impares += 1

    numero = int(input("Ingrese un numero (0 para terminar): "))

print("Cantidad de pares:", pares)
print("Cantidad de impares:", impares)
print("Fin del programa")

