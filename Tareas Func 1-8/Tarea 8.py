# 8. Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que aparece C2 dentro 
# de C1. Si no aparece o lo hace una sola vez, devolver None. "Esto es una estatua", "st"->13 / 
# "Esto es una estatua", "una" -> None
def seg_apar(c1, c2):
    prim = c1.find(c2)
    if prim == -1:
        return None

    seg = c1.find(c2, prim + 1)
    if seg == -1:
        return None

    return seg

print(seg_apar("Escala del disco", "sc"))
print(seg_apar("Escala del disco", "del"))

# Martu: Perfecto!