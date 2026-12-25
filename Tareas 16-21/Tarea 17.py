# Dada una lista de mediciones de distancia realizadas por un robot, generar una nueva lista que contenga
#  las diferencias entre cada medición y la anterior.
# Ejemplo:
# [100, 85, 70, 75, 50]
# Resultado:
# [-15, -15, 5, -25]

Datos = [1, 2, 3]
dif2 = []
for dato in range(len(Datos)-1):
    dif = Datos[dato + 1] - Datos[dato]
    dif2.append(f"{dif:+}")

print(dif2)

# Martu: Está casi perfecto! Tendrías que armar una lista con las diferencias en lugar de imprimirlas directamente :).

# Martu: Excelente!