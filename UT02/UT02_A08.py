"""Bucles sin sentencias de salto"""
# Parte A. Reescribe sin sentencias de salto bucle1.py, con lectura anticipada, y bucle2.py, con un while
# controlado por su condición, de modo que se comporten igual (apartados 2.2 y 3.2) (ver página siguiente).
# Parte B. Sin ejecutarlo, predice la salida de prediccion.py y escríbela como comentario. Después, ejecútalo y
# explica las diferencias (apartado 3.3).

"""Pide la contraseña hasta que se escribe la correcta."""
Programa que pide la contraseña hasta que se escribe la correcta.
CLAVE = "python26"

intentos = 1
texto = input("Contraseña: ")

while texto != CLAVE:
     intentos += 1
     print("Contraseña incorrecta")
     texto = input("Contraseña: ")
print("Acceso concedido en el intento", intentos)

# Programa que muestra el menor divisor mayor que 1 de un número.

numero = int(input("Número (mayor que 1): "))

 divisor = 2

 while numero % divisor != 0:
    divisor +=1

print("Menor divisor:", divisor)

# Bucle 1
for n in range(1, 8):
    if n % 2 == 0:
    print(n, end=" ")
print()

# Bucle 2
total = 0
for n in range(1, 6):
    if n == 3:

total += n

print("Total:", total)





