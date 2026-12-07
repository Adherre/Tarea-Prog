"""Suma de los numeros hasta un 0"""

numero = int(input("Número (0 para terminar): "))

# Variables
contador = 0
total = 0
positivos = 0

# Bucle while con centinela
while numero != 0:
    contador += 1
    total += numero

    if numero > 0:
        positivos += 1

    numero = int(input("Número (0 para terminar): "))

# Resultados
print(f"Números leídos: {contador}")
print(f"Suma: {total}")
print(f"Positivos: {positivos}")

# Si el primer número es 0 simplemente saldra saldra 0 en los 3 print
# ya que directamente terminamos y no lee nada ni suma nada ni hay ningún positivo