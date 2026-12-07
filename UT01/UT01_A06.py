"""Identificadores de las variables"""
from socketserver import ForkingMixIn

from UT01.A04.UT01_A12 import total

#Parte A: Clasifica los identificadores dados en válidos y adecuados, válidos pero desaconsejados,
# o no válidos, e indica el motivo.
# Escribe la clasificación como comentarios al final del fichero programa.py.
# Parte B: Corrige el programa dado con nombres significativos y sustituye el 15 de la línea 5
# por la variable que corresponda. Debe mostrar Precio final: 68.0.

# Parte A
precio_final # Válido y adecuado(significativo y en snake_case)
Precio_Final # Válido y adecuado(significativo)
1er_premio # No válido(empieza por un dígito)
_contador # Válido y adecuado(significativo y en snake_case)
total1$ # Válido y adecuado(significativo
importe total # Válido y adecuado(significativo y en snake_case)
for # No válido(palabra reservada)
For # Válido(tiene mayuscula la primera por lo tanto no consta como variable)
1en # No válido(empieza por un dígito)
anio_nacimiento # Válido y adecuado(significativo y en snake_case)
nombre-alumno # No válido(el guión se interpreta como una resta)
MAX_ALUMNOS # Válido y adecuado(constantes en MAYUSCULAS)

# Parte B
"""Calcula el precio final de un producto con descuento."""

PrecioBase = 80
porcentaje_descuento = 15
descuento = PrecioBase * 15 / 100
sum = PrecioBase - descuento
x = sum
print("Precio final:", x)