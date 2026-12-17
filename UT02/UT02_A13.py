"""Lectura validada de notas entre 0 y 10"""
# Pide las notas de tres actividades y muestra su media con dos decimales y coma decimal (apartado 5.6) (ver
# página siguiente).
# Cada nota se lee con la función leer_nota(), que repite la lectura hasta obtener un número entre 0 y 10
# (con coma o punto) y lo devuelve, con un mensaje distinto para cada error.
# Las funciones se estudian en UT03: completa el esqueleto, sustituyendo ... por la lectura validada de E5.5, y
# llama a la función una vez por nota.

def leer_nota():
    """Pide una nota hasta que es valida y la devuelve."""

    valido = False

    while not valido:
        texto = input("Nota (0-10): ")

        try:
            nota = float(texto.replace(",","."))

            if nota >= 0 and nota <= 10:
                valido = True
            else:
                print("La nota debe estar entre 0 y 10")

        except ValueError:
            print(texto, "no es un numero valido")

    return nota

print("Notas de las tres actividades")

nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

media = (nota1 + nota2 + nota3) / 3

print(f"Nota media: {media:.2f}".replace(".",","))