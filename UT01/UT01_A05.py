"""Comprueba el tipo de distintos valores y expresiones."""


#Parte A valores
print(type(17))   # predicción: class'int'
print(type(-3.0))  # prediccion: class'float'
print(type("17"))  # prediccion: class'str'
print(type('False'))  # prediccion: class'str'
print(type(False))  # prediccion: class'bool'
print(type(None))  # prediccion: class'NoneType'
print(type(1e3))  # prediccion: class'float'
print(type(""))  # prediccion: class'str'
print(type(0))  # prediccion: class'int'
print(type(2_500))  # prediccion: class'int'

#Parte B expresiones
print(type(7 + 2)) # predicción: class:'int'
print(type(7 + 2.0)) # predicción: class'float'
print(type(8 / 2)) # predicción: class'int'
print(type("7" +"2")) # prediccion: class'str'
#print(type(3 * 1.5)) # predicción: class'float'
print(type(True + 1)) # predicción: class'int'
#print(type("7" + 2)) # prediccion;: TypeError por que python no permite sumar un str con un int
