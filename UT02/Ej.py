"""Lista de la compra"""

MENSAJE = ("Introduzca el precio de la compra (0 para finalizar): ")

total = 0
articulos = 0
precio = float(input(MENSAJE).replace(",", "."))

while precio != 0:
    total += precio
    articulos += 1
    precio = float(input(MENSAJE).replace(",", "."))
print("Articulos:", articulos)
print(f"Total de la compra: {total}".replace(".", ","))