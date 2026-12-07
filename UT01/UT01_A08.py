#1.Convierte la distancia de un maratón, 42,195 km, a metros y a millas.
#2.Los factores de conversión (1000 m por km y 1,609344 km por milla) son constantes; la distancia
#y cada resultado, variables con nombres significativos.
#3.Muestra un título de varias líneas con triples comillas, que incluya la palabra "maratón" entre
#comillas dobles.
#Muestra cada resultado con la unidad, un tabulador (\t) y el valor, y al final la ruta
#C:\DAW\ut01 como cadena raw.


# Constantes de conversión
METROS_POR_KM = 1000
KM_POR_MILLA = 1.609344

#Distancia del maratón
distancia_km = 42.195

#Cálculos
distancia_metros = distancia_km * METROS_POR_KM
distancia_millas = distancia_km / KM_POR_MILLA

# Título de varias líneas con triples comillas
print(r"""Se va a realizar una "maraton" de 26,218 millas por todo Madrid, 
empezando en Plaza España,pasando por un circuito planeado en el parque Retiro, 
y dirigiendose a Recoletos.""")


print("La maraton es de: " )
print("Metros:\t", distancia_metros)
print("Millas:\t", distancia_millas)

# Mostrar la ruta como cadena raw
print(r"C:\DAW\ut01")
