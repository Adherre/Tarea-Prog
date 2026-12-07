"""Evaluación de expresiones y año bisiesto."""

# Parte A:Evalúa a mano las expresiones dadas (ver página siguiente), indicando el orden de los
# operadores, y comprueba el resultado en la consola.
# Parte B: Un año es bisiesto si es divisible entre 4 y no entre 100, salvo que lo sea entre 400.
# Asigna a es_bisiesto la expresión booleana para el año guardado en anio, sin estructuras de
# control.
# Comprueba que es verdadera para 2024 y 2000, y falsa para 1900 y 2026.

#Parte A
print(5 + 3 * 2 ** 2) # Orden: primero la potencia(2 ** 2), segundo la multiplicación(4 * 3), tercero la suma(12 + 5).
print((5 + 3) * 2 ** 2) # Orden: primero el parentesis(5 + 3) luego 2 ** 2 y luego a multiplicación.
print(17 // 5 * 5 + 17 % 5) # Orden: primero el entero 17//5, luego la multiplicación, luego el entero.
# y por ultimo la suma
print(-9 // 4 and -9 % 4) # Orden: primero el operador -9 // 4 y luedo el resto -9 % 4 quedando -3 y 3 por lo tanto es 3.
print(not 3 > 2 or 1 == 1.0) # Orden: primero 1 == 1.0 (True) y luego not 3 > 2(False), False or True = true.
print(4 > 2 > 1) # Orden: 4 > 2 = True, 2 > 1 = True, el resultado es true.
print("casa" < "Casa") # Orden: casa, es mayor que Casa por que en el orden de preferencia van las minusculas primero = False
print(3 > 2 and "a" in "hola" or 1 / 0 > 0) # Orden: primero 1 / 0 > 0 = True, 3 > 2 = True, "a" in "hola = True,
# True and True = True, True or True = True.
print(2 ** -1) # Orden: el resultdo es 0.5

#Parte B
anio = 2026

es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(es_bisiesto) # Resultado = 2024(True), 2000(True), 1900(False),2026(False)
