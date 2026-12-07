"""Datos de un estudiante"""

# Parte 1: Pide el nombre, la edad y las notas de tres actividades; las notas pueden escribirse con coma
# decimal.
# Parte 2:Muestra un saludo personalizado, la edad que tendrá el año que viene y la nota media, como en
# el ejemplo de ejecución


Nombre = input("Nombre: ")
cumpleanios = int(input("Edad: ")) + 1
Nota_1 = float(input("Nota 1: ").replace(",","."))
Nota_2 = float(input("Nota 2: ").replace(",","."))
Nota_3 = float(input("Nota 3: ").replace(",","."))
Nota_media = (Nota_1 + Nota_2 + Nota_3) /3
print("Hola, Adri!", "El año que viene tendras", cumpleanios, ".", "Tu nota media es", Nota_media, sep=" ")
