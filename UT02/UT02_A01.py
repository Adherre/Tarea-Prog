"""Mayor de tres números y paridad"""


Primer_numero = int(input("Primer numero: "))
Segundo_numero = int(input("Segundo numero: "))
Tercer_numero = int(input("Tercer numero: "))

if Primer_numero >= Segundo_numero and Primer_numero >= Tercer_numero:
    mayor = Primer_numero
    print("El numero mayor es", mayor)
elif Segundo_numero >= Primer_numero and Segundo_numero >= Tercer_numero:
    mayor = Segundo_numero
    print("El numero es mayor es", mayor)
else:
    mayor = Tercer_numero
    print("El numero mayor es", mayor)

if mayor % 2 == 0:
    print("es par")
else:
    print("es impar")

if mayor % 5 == 0:
    print(mayor, "es múltiplo de 5")
else:
    print(mayor, "no es múltiplo de 5")