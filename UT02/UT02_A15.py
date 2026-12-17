"""Cajero automático simplificado"""

saldo = 100
opcion = ""

class SaldoInsuficienteError(Exception):
    """El saldo es menor que 0"""
class ImporteNoValidoError(ValueError):
    """El importe no es valido"""
while opcion != 0:
    opcion = int(input("Ingrese una opcion: "))
    match opcion:
        case 1:
            try:
                importe = float(input("Ingrese una cantidad: "))
                if importe < 0:
                    raise ImporteNoValidoError("Importe no valido")
                saldo = saldo + importe
            except ImporteNoValidoError as error:
                print(error)
            except ValueError:
                print("Ingrese un numero valido")

        case 2:
            try:
                importe = float(input("Cantidad a retirar: "))
                saldo = saldo - importe
                if saldo < 0:
                    raise SaldoInsuficienteError("No dispone de esa cantidad")
            except SaldoInsuficienteError as error:
                print(error)
            except ValueError:
                print("Ingrese un numero valido")

        case 3:
            print(f"Saldo: {saldo}".replace(".", ","))

        case 0:
            print("Vuelva pronto!")
        case _:
            print("Opción no valida")




