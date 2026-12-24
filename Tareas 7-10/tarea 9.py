# 9. Dada una palabra, imprimir "Longitud válida" si tiene 6 o más caracteres.

# palabra1="playa"
# palabra2="sombrilla"

# if len(palabra1) > 5:
#     print(f"{palabra1}: Válida")
# else:
#     print(f"{palabra1}: Inválida")

# if len(palabra2) > 5:
#     print(f"{palabra2}: Válida")
# else:
#     print(f"{palabra2}: Inválida")

# palabra1="tiranosaurio"

# if len(palabra1) > 5:
#     print(f"{palabra1}: Válida")
# else:
#     print(f"{palabra1}: Inválida")

# Martu: Está bien pensado, pero hay un pequeñiiisimo detalle. El enunciado dice "6 o más caracteres", pero vos estás usando "mayor a 6"...
# Otra cosa, no hace falta hacer varios bloques condicionales (mucha repetición de código). En lugar de hacer eso, te agrego un
# TODO: Hacé una lista de palabras y pensá de qué manera podés hacer que todos sus elementos pasen por la condición de la consigna,
# pensá de qué manera podrías iterar sobre la lista... :)

palabras = ["playa", "sombrilla", "tiranosaurio"]

for palabra in palabras:
    if len(palabra) > 9:
        print(f"{palabra}: Válida")
    else:
        print(f"{palabra}: Inválida")

# Martu: Excelente!