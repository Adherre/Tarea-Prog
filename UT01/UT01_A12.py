"""Comentarios útiles"""

# Parte A. Añade al programa prestamo.py la cadena de documentación y los comentarios útiles
# que necesite, y mejora los nombres que no sean significativos.
# Parte B. Reescribe los comentarios del programa triangulo.py para que sean útiles, y elimina
# los que sobren.

#Parte A
capital = 12000 # El capital se traduce en euros
interes_anual = 4.5 # Porcentaje de interes
anios = 5

interes_mensual = interes_anual / 100 / 12 # Conversión de interes anual a mensual
mensualidades = anios * 12 # Número total de mensualidades
cuota = capital * interes_mensual / (1 - (1 + interes_mensual) ** -mensualidades)
total = cuota * mensualidades
print(cuota)
print(total - capital)

# Parte B
base = 7
altura = 4

area = base * altura / 2 # Formula para calcular el area

print(area)