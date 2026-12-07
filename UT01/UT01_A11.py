"""Conversiones de tipo y temperatura en Farenheit."""

# Parte A: Predice el resultado de las conversiones dadas, o el error que producen, y compruébalo
# en la consola.
# Parte B. Lee una temperatura en grados Celsius, que puede tener coma decimal, y muéstrala en
# Fahrenheit (F = C × 9 / 5 + 32). Con 21,5 debe mostrar 70.7.

#Parte A
print(int("15") + 5) # predicción: 20
print(int(7.8)) # predicción: 7
print(int(-7.8)) # predicción: -7
print(float("2.50")) # predicción:2.5
print(str(3) * 3) # predicción: nueve
print(round(4.5)) # predicción: 4
print(round(5.5)) # predicción: 6
print(round(3.14159, 3)) # predicción: 3.141
print(True + True + 0,5) # predicción: True
print(bool("0")) # predicción: False
print(int("7.0")) # predicción: 7
print(float("1,5")) # predicción: 1.5

#Parte B

celsius = float(input("Introduce la temperatura").replace(",", "."))
farenheit = celsius * 9 / 5 + 32
print(farenheit)