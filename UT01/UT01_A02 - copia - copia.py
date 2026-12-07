"""Comprueba la instalación de Python y del IDE."""

import platform
import sys

print("Versión de Python:", platform.python_version())
print("Intérprete:", sys.executable)
print("Sistema:", platform.system(), platform.release())

#La versión de Pyyhon coincide con el interprete