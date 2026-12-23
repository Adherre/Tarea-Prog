# Repositorio del módulo de Programación

**Alumno/a:** [Adrián Herrero Pascual]
**Ciclo:** [Desarrollo de aplicaciones WEB]
**Módulo:** Entornos de desarrollo

# Repositorio de Programación

Este repositorio contiene los ejercicios y actividades del módulo de Programación.

En él se guardarán los trabajos realizados durante el curso utilizando Git y GitHub.                             |


Dentro de cada carpeta, los ejercicios son archivos `.py` con el formato `UTxx_Axx` (por ejemplo, `UT01_A01.py` es la actividad 1 de la unidad 1).

## Requisitos

- Python 3.10 o superior
- Git

## Cómo ejecutar los ejercicios

El entorno virtual (`.venv/`) no está incluido en el repositorio, porque depende del equipo y se puede volver a crear en cualquier momento.

1. Clonar o descargar el repositorio y situarse en su carpeta raíz.

2. Crear el entorno virtual:

   ```bash
   python -m venv .venv
   ```

3. Activarlo:

   ```bash
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # Windows (cmd)
   .venv\Scripts\activate.bat

   # Linux / macOS
   source .venv/bin/activate
   ```

4. Ejecutar un ejercicio indicando su ruta:

   ```bash
   python UT01/UT01_A01.py
   python UT02/UT02_A01.py
   ```

## Qué no se versiona

El archivo `.gitignore` excluye lo que no debe formar parte del repositorio:

- `.venv/`: entorno virtual.
- `__pycache__/` y `*.pyc`: archivos generados por el intérprete.
- `.idea/`: configuración personal de PyCharm.
- `.env` y `*.env`: archivos con contraseñas o claves.
