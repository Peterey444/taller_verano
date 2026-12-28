# 1. Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres.
#  Si tiene un nro impar de caracteres, completar el último par con guión bajo. 
# "Un ejemplar"->["Un", " e", "je", "mp","la", "r_"] 

def div_gui(texto):
    if len(texto) % 2 != 0:
        texto += "_"

    pares = []
    for i in range(0, len(texto), 2):
        pares.append(texto[i : i + 2])

    return pares

tex_imp = "programar"
tex_par = "aire"

print(div_gui(tex_imp))
print(div_gui(tex_par))

# Martu: Bien!!