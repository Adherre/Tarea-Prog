"""Calculadora de cuatro operaciones"""

num1 = float(input("Ingrese un numero: ").replace(".",","))
num2 = float(input("Ingrese un numero: ").replace(".",","))
operacion = str(input("Elija una operación"))

# Ejecución de menú

match operacion:

    case "+":
        print(f"resultado: {num1 + num2:.2f}".replace(".",","))

    case "-":
        print(f"resultado: {num1 - num2:.2f}".replace(".",","))

    case "x" "*":
        print(f"resultado: {num1 * num2:.2f}".replace(".",","))

    case "/":
        # Error con valor 0
        if num2 == 0:
            print("No se puede dividir por 0")
        else:
            print(f"resultado: {num1 / num2:.2f}".replace(".",","))
    case _:
        print(f"Operacion no valida {operacion}")