# 📚 Repositorio de Programación

Repositorio académico del módulo de **Entornos de Desarrollo**, perteneciente al ciclo formativo de **Desarrollo de Aplicaciones Web (DAW)**.

## 👨‍🎓 Datos del alumno

| Campo | Información |
|---|---|
| **Alumno** | Adrián Herrero Pascual |
| **Ciclo formativo** | Desarrollo de Aplicaciones Web |
| **Módulo** | Entornos de Desarrollo |

## 📖 Descripción

Este repositorio contiene los ejercicios y actividades realizados durante el curso.

En él se almacenarán los trabajos desarrollados utilizando **Python**, así como las herramientas de control de versiones **Git y GitHub**.

Los ejercicios están organizados en carpetas correspondientes a cada unidad de trabajo (UT).

Cada ejercicio utiliza archivos `.py` siguiendo la siguiente nomenclatura:

`UTxx_Axx.py`

Por ejemplo:
- `UT01_A01.py`: actividad 1 de la unidad 1.
- `UT02_A01.py`: actividad 1 de la unidad 2.

## 🛠️ Requisitos

Para trabajar con este repositorio es necesario tener instalados:

- **Python 3.10** o superior.
- **Git**.

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

Clona o descarga el repositorio y accede a su carpeta raíz.

### 2. Crear el entorno virtual

El entorno virtual (`.venv/`) no está incluido en el repositorio, ya que depende de cada equipo y puede generarse de nuevo cuando sea necesario.

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

Según el sistema operativo, utiliza el comando correspondiente:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 4. Ejecutar los ejercicios

Para ejecutar un ejercicio, utiliza Python indicando la ruta del archivo:

```bash
python UT01/UT01_A01.py
python UT02/UT02_A01.py
```

## 📁 Estructura del repositorio

La organización de los archivos sigue una estructura por unidades de trabajo:

```text
Repositorio/
│
├── UT01/
│   └── UT01_A01.py
│
├── UT02/
│   └── UT02_A01.py
│
├── .gitignore
└── README.md
```

*Nota: la estructura mostrada es un ejemplo orientativo.*

## 🚫 Archivos excluidos del repositorio

El archivo `.gitignore` contiene las reglas necesarias para evitar subir archivos innecesarios, temporales o que puedan contener información sensible.

Entre ellos se encuentran:

| Archivo o carpeta | Descripción |
|---|---|
| `.venv/` | Entorno virtual de Python. |
| `__pycache__/` | Archivos de caché generados por Python. |
| `*.pyc` | Archivos compilados de Python. |
| `.idea/` | Configuración personal de PyCharm. |
| `.env` y `*.env` | Archivos que pueden contener contraseñas o claves privadas. |

---

**Repositorio académico – Desarrollo de Aplicaciones Web (DAW)**