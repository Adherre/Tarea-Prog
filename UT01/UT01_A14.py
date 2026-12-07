"""Factura alineada en formato europeo"""
# 1.Guarda en variables el concepto, las unidades y el precio de cada línea, y el IVA como constante.
# 2.Calcula los importes, la base imponible, el IVA y el total.
# 3.Muestra la factura alineada en columnas, con los importes en formato europeo, dos decimales y
# el símbolo del euro

"""Factura alineada en formato europeo."""

# Datos de la factura
concepto1 = "Teclado"
unidades1 = 2
precio1 = 25.50

concepto2 = "Ratón"
unidades2 = 3
precio2 = 12.75

concepto3 = "Monitor"
unidades3 = 1
precio3 = 150.00

IVA = 21

importe1 = unidades1 * precio1
importe2 = unidades2 * precio2
importe3 = unidades3 * precio3

base_imponible = importe1 + importe2 + importe3

importe_iva = base_imponible * IVA / 100
total = base_imponible + importe_iva

# Factura
print(f"{' FACTURA ':=^45}")
print(f"{'Concepto':<12}{'Unidades':>10}{'Precio':>11}{'Importe':>12}")
print("-" * 45)

print(f"{concepto1:<12}{unidades1:>10}{(f'{precio1:.2f}'.replace('.', ',')):>10} €{(f'{importe1:.2f}'.replace('.', ',')):>10} €")
print(f"{concepto2:<12}{unidades2:>10}{(f'{precio2:.2f}'.replace('.', ',')):>10} €{(f'{importe2:.2f}'.replace('.', ',')):>10} €")
print(f"{concepto3:<12}{unidades3:>10}{(f'{precio3:.2f}'.replace('.', ',')):>10} €{(f'{importe3:.2f}'.replace('.', ',')):>10} €")

print("-" * 46)
print(f"{'Base imponible:':<25}{(f'{base_imponible:.2f}'.replace('.', ',')):>19} €")
print(f"{'IVA (21%):':<25}{(f'{importe_iva:.2f}'.replace('.', ',')):>19} €")
print(f"{'TOTAL:':<25}{(f'{total:.2f}'.replace('.', ',')):>19} €")