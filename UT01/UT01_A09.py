"""DESGLOSE DE UNA CANTIDAD DE SEGUNDOS."""
# Desglosa en horas, minutos y segundos la cantidad guardada en segundos_totales, con la
# división entera y el resto
HORA = 3600
MINUTO = 60
SEGUNDO = 1
DIA= HORA * 24

# 59 = 0 dias 0 h 0 min 59 s
# 3600 = 0 dias 1 h 0 min 0 s
# 86399 = 0 dias 23 h 59 min 59 s
# 200000 = 2 dias 7 h 33 min 20 s

segundos_totales = 200000

dias = segundos_totales // 86400
horas = (segundos_totales % 86400) // 3600
minutos = (segundos_totales % 3600) // 60
segundos = segundos_totales % 60

print(segundos_totales, "segundos son", dias, "dias", horas, "h", minutos, "min", segundos, "s")