# Dada una lista de mediciones de distancia realizadas por un robot, generar una nueva lista que contenga
#  las diferencias entre cada medición y la anterior.
# Ejemplo:
# [100, 85, 70, 75, 50]
# Resultado:
# [-15, -15, 5, -25]

Datos = [90, 55, 15, 75, 80, 45, 40, 50, 65, 20]
for dato in range(len(Datos)-1):
    dif = Datos[dato + 1] - Datos[dato]
    print(f"{dif:+}")