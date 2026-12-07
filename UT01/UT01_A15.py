"""Porcentaje de aprobados por grupo"""
# 1.Guarda en variables el número de estudiantes matriculados y aprobados de cada grupo.
# 2.Calcula los totales y los porcentajes.
# 3.Muestra la tabla con los porcentajes con un decimal, coma decimal y el símbolo % separado por
# un espacio, alineados a la derecha.


# 1.º DAW D
matriculados_d = 30
aprobados_d = 24
# 1.º DAW V
matriculados_v = 28
aprobados_v = 19
# 1.º ASIR
matriculados_asir = 31
aprobados_asir = 27

total_matriculados = matriculados_d + matriculados_v + matriculados_asir
total_aprobados = aprobados_d + aprobados_v + aprobados_asir
porcentaje_d = aprobados_d * 100 / matriculados_d
porcentaje_v = aprobados_v * 100 / matriculados_v
porcentaje_asir = aprobados_asir * 100 / matriculados_asir
porcentaje_total = total_aprobados * 100 / total_matriculados


print(f"{'Grupo':<15}{'Matriculados':>13}{'Aprobados':>11}{'Porcentaje':>12}")
print("-" * 51)

print(f"{'1.º DAW D':<15}{matriculados_d:>13}{aprobados_d:>11}{(f'{porcentaje_d:.1f}'.replace('.', ',') + ' %'):>12}")
print(f"{'1.º DAW V':<15}{matriculados_v:>13}{aprobados_v:>11}{(f'{porcentaje_v:.1f}'.replace('.', ',') + ' %'):>12}")
print(f"{'1.º ASIR':<15}{matriculados_asir:>13}{aprobados_asir:>11}{(f'{porcentaje_asir:.1f}'.replace('.', ',') + ' %'):>12}")

print("-" * 51)
print(f"{'Total':<15}{total_matriculados:>13}{total_aprobados:>11}{(f'{porcentaje_total:.1f}'.replace('.', ',') + ' %'):>12}")
