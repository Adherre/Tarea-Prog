"""Lee dos números reales y muestra su cociente."""
# Lee dos números reales, con coma decimal, y muestra su cociente con dos decimales y coma decima
try:
    dividendo = float(input("Dividendo: "))
    divisor = float(input("Divisor:"))

    cociente = dividendo / divisor

except ValueError:
    print("Valor invalido")

except ZeroDivisionError:
    print("El divisor no puede ser 0")

else:
    print(f"Cocoente: {cociente:.2f}".replace(".","."))

finally:
    print("Operación terminado")
