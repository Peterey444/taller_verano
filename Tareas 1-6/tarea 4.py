# 4. Dada una cadena, indicar si están todos sus caracteres en mayúsculas 
# (la cadena tiene caracteres alfanuméricos, numéricos y espacios).

texto_normal="estoy programando"
texto_mayus="ESTOY PROGRAMANDO"

print(f"¿Los dos textos son lo mismo? {texto_normal == texto_mayus}")
# (Codigo Viejo)
# Martu: Muy bien!! Te invito a que investigues si existe un método que permita verificar
# directamente si una cadena está en mayúsculas.
print()

texto1="SOY SANTIAGO"
texto2="soy santiago"

print(f"'SOY SANTIAGO'Está en mayus: {texto1.isupper()}")
print(f"'soy santiago'Está en MINUSCULAS: {texto2.islower()}")

# Martu: Perfecto!