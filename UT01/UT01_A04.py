"""Muestra el intérprete y si es un entorno virtual."""

# Modificación para practicar Giff diff

import sys

print("Intérprete:", sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)
# Primero: consultamos cd y el directorio donde queremos crear el entorno
# Segundo: ponemos python -m venv .venv_prog para crear el entorno
# Tercero: ponemos .\.venv_prog\Scripts\activate para activar el entorno
# Por ultimo deactvate para salir de él