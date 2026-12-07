"""Precio de una entrada de cine"""


PRECIO_GENERAL = 9
PRECIO_REDUCIDO = 6
SUPLEMENTO = 1
DESCUENTO = 0.25

edad = int(input("Introduce tu edad: "))
dia = int(input("Día de la semana (1-7): "))

if edad < 0 or dia < 1 or dia > 7:
    print("Datos no válidos")

else:
    # Calcular precio según la edad
    if edad < 12 or edad > 64:
        precio = PRECIO_REDUCIDO
    else:
        precio = PRECIO_GENERAL

    # Suplemento sábado y domingo
    if dia == 6 or dia == 7:
        precio == PRECIO_GENERAL
        precio = precio + SUPLEMENTO

    # Descuento miércoles
    if dia == 3:
        precio = precio * (1 - DESCUENTO)

    # Mostrar resultado
    print(f"El precio de la entrada es: {precio:.2f} €")
