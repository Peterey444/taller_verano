#2. Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena. ".....casa"->5.
# def pun_ini(tex):
#     cont = 0

#     for carac in tex:
#         if carac == ".":
#             cont += 1
#         else:
#             break
#     return cont

# res1 = pun_ini("....casa")
# res2 = pun_ini("..perro...")
# res3 = pun_ini("gato....")
# print("Evaluemos cuantos puntos hay antes de las palabras:")
# print(f"Palabra 1: {res1}")
# print(f"Palabra 2: {res2}")
# print(f"Palabra 3: {res3}")

# Martu: Excelente! Una manera más sencilla de hacerlo, sería usar el método lstrip()... TODO!!

def pun_ini(tex):
    sin_pun = tex.lstrip(".")
    return len(tex) - len(sin_pun)

res1 = pun_ini("....casa")
res2 = pun_ini("..perro...")
res3 = pun_ini("gato....")

print("Evaluemos cuantos puntos hay antes de las palabras:")
print(f"Palabra 1: {res1}")
print(f"Palabra 2: {res2}")
print(f"Palabra 3: {res3}")

# Martu: Perfecto!!