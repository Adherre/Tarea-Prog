"""Calcula lo que paga cada alumno por el viaje de fin de curso."""

IVA = 0.10
SEGURO = 6.5
PLAZOS = 3

alumnos = int(input("Alumnos que viajan: "))
precio_autobus = float(input("Precio del autobús (€): "))
precio_noche = 48.5
noches = 3

coste_hotel = precio_noche * noches
coste_autobus = precio_autobus / alumnos
total_alumno = coste_hotel + coste_autobus + IVA + SEGURO
print("Total por alumno:", round(total_alumno, 2), "€")
plazo = round(total_alumno / PLAZOS, 2)
print("Pagará en", PLAZOS, "plazos de " + plazo + " €")