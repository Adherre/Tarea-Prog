"""Presupuesto de una parcela"""
# 1.Reescribe el programa dado para que cada dato esté en una variable con un nombre significativo, sin
# valores literales repetidos.
# 2.Añade las variables perimetro y area, calculadas una sola vez, y úsalas en los costes.
# 3.Amplía la salida indicando el perimetro, el area y el coste_total, que debe ser de 3774.0 euros.

"""Presupuesto de vallado y césped de una parcela."""

print("Parcela de", 32.5, "x", 18, "metros")
print("Vallado:", (32.5 * 2 + 18 * 2) * 12.75, "euros")
print("Césped:", 32.5 * 18 * 4.25, "euros")

"""Presupuesto de vallado y césped de una parcela."""

# Datos de la parcela
largo_parcela = 32.5
ancho_parcela = 18
precio_vallado = 12.75
precio_cesped = 4.25
perimetro_parcela = largo_parcela * 2 + ancho_parcela * 2
area = largo_parcela * ancho_parcela
coste_vallado = perimetro_parcela * precio_vallado
coste_cesped = area * precio_cesped
coste_total = coste_vallado + coste_cesped


print("Parcela de", largo_parcela, "x", ancho_parcela, "metros")
print("Perímetro:", perimetro_parcela, "metros")
print("Área:", area, "metros cuadrados")
print("Vallado:", coste_vallado, "euros")
print("Césped:", coste_cesped, "euros")
print("Coste total:", coste_total, "euros")