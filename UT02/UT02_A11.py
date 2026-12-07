"""Piedra, papel o tijera"""


import random
maximo = 3
minimo = 1

victorias_usuario = 0
victorias_maquina = 0
empates = 0


MENU = ("1.Piedra "
        "2.Papel "
        "3.Tijera ")

opcion = ""
while victorias_usuario < 3 and victorias_maquina < 3:
    print(MENU)
    opcion = int(input("Opción del 1 al 3: "))

    maquina = random.randint(minimo, maximo)


    match opcion:
        case 1:
            if maquina == 1:
                print("Maquino saca piedra")
                print("Empate")
                empates += 1
            elif maquina == 2:
                print("Maquina saca papel")
                print("Gana la maquina")
                victorias_maquina += 1
            else:
                print("Maquina saca tijera")
                print("Gana el usuario")
                victorias_usuario += 1
            print("Marcador (usuario - máquina):",victorias_usuario,"-",victorias_maquina)


        case 2:
            if opcion == maquina:
                print("Maquina saca papel")
                print("Empate")
                empates += 1
            elif maquina == 1:
                print("Maquina saca piedra")
                print("Gana el usuario")
                victorias_usuario += 1
            else:
                print("Maquina saca tijera")
                print("Gana la máquina")
                victorias_maquina += 1
            print(f"Marcador {victorias_usuario} - {victorias_maquina}")

        case 3:
            if opcion == maquina:
                print("Maquina saca tijera")
                print("Empate")
                empates += 1
            elif maquina == 1:
                print("Maquina saca piedra")
                print("Gana la maquina")
                victorias_maquina += 1
            else:
                print("Maquina saca papel")
                print("Gana el usuario")
                victorias_usuario += 1
            print(f"Marcador {victorias_usuario} - {victorias_maquina}")



    if victorias_usuario == 3:
        print("Gana el usuario!")
    else: 
        print("Gana la maquina!")




