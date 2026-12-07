"""Suma de los pares y vocales de un texto"""

# Parte A. Lee n y suma los pares de 2 a n de dos formas: con while y un contador que avanza de 2 en 2, y con for
# y range() con paso. Muestra ambos resultados.
# Parte B. Lee un texto y cuenta sus vocales, en mayúsculas o minúsculas y con o sin tilde. Recórrelo con for y usa
# in. Pista: puedes utilizar una constante con el contenido "aeiouáéíóúüAEIOUÁÉÍÓÚÜ".

#Parte A
n = int(input("n: "))
resultado_while = 0
resultado_for = 0
contador = 2

# Acumulador while

while contador <= n:
    resultado_while += contador
    contador +=2

# Acumulador for

for contador in range(2, n + 1, 2):
    resultado_for += contador
    contador +=2

# Resultados

print(f"Suma de los pares (while): {resultado_while}")
print(f"Suma de los pares (for): {resultado_for}")

# Parte B

VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"

texto = input("Texto: ")
contador_vocales = 0

for letra in texto:
    if letra in VOCALES:
        contador_vocales += 1

print(f"El texto tiene {contador} vocales.")