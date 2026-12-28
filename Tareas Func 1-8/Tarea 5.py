# 5. Dado una cadena, devolver la cadena con cada palabra invertida. 
# La cadena tiene sólo caracteres alfanuméricos y espacios. "Esto es ejemplo"->"otsE se olpmeje"
def cad_rev(pal):
    return pal[::-1]

cad = "Sensor de temperatura"
print(cad_rev(cad))

# Martu: Rehacer. El ejercicio pide invertir cada palabra, no la cadena entera. El orden de las palabras de la cadena tiene 
# que mantenerse... :)