"""Programa con funciones de un videojuego"""

PUNTOS_NIVEL = 1000

def mostrar_cabecera(jugador: str) -> str:
    """Mostrar la cabecera de un videojuego"""
    print(f"Partida de {jugador}" * "*")


def calcular_nivel(experiencia: int) -> int:
    """Calcula la niveles de experiencia"""
    nivel = 1 + (experiencia / PUNTOS_NIVEL)
    return nivel
def obtener_rango(nivel) -> int:
    """Obtener niveles de experiencia"""
