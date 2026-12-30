# 5. Dado una cadena, devolver la cadena con cada palabra invertida. 
# La cadena tiene sólo caracteres alfanuméricos y espacios. "Esto es ejemplo"->"otsE se olpmeje"
# def cad_rev(pal):
#     return pal[::-1]

# cad = "Sensor de temperatura"
# print(cad_rev(cad))

# Martu: Rehacer. El ejercicio pide invertir cada palabra, no la cadena entera. El orden de las palabras de la cadena tiene 
# que mantenerse... :)

def cad_rev(cad):
    pal = cad.split(" ")
    res = []

    for pa in pal:
        res.append(pa[::-1])

    return " ".join(res)

cadena = "Sensor de temperatura"
print(cad_rev(cadena))

# Martu: Perfecto!