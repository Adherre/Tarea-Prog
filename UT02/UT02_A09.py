"""Menú que convierta unidades de longitud y de temperatura hasta elegir opción de salida"""

# Variables
KM_A_MILLAS = 0.621371

opcion = ""

# Menu del programa
while opcion != "0":
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Celsius a Farenheit")
    print("4. Farenheit a Celsius")
    print("0. Salir")

    opcion = input("Opción: ")

    match opcion:
        case "1":
            km = float(input("Ingrese los KM: ").replace(",", "."))
            millas = km * KM_A_MILLAS
            print(f"{km:.2f}".replace(".",","),"kilometros",f"son {millas:.2f}".replace(",", "."),"millas")

        case "2":
            millas = float(input("Ingrese las Millas: ").replace(",", "."))
            km = millas / KM_A_MILLAS
            print(f"{millas:.2f}".replace(".",","),"millas",f"son {km:.2f}".replace(",", "."),"kilometros")

        case "3":
            celsius = float(input("Ingrese los grados Celsius: ").replace(",", "."))
            fahrenheit = celsius * 9 / 5 + 32
            print(f"{celsius:.2f}".replace(",", "."),"grados celsius",f"son {fahrenheit:.2f}".replace(",", "."),"fahrenheit")

        case "4":
            fahrenheit = float(input("Ingrese los grados Farenheit: ").replace(",", "."))
            celsius = (fahrenheit - 32) * 5 / 9
            print(f"{fahrenheit:.2f}".replace(".",","),"grados fahrenheit",f"son {celsius:.2f}".replace(",","."),"ºC")

        case "0":
            print("Fin del programa.")

        case _:
            print("Opción invalida.")



