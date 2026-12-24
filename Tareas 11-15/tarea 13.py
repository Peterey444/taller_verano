# 13. Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones, 
# o False en caso contrario:
# - Tiene exactamente nueve caracteres.
# - Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
# - Los tres caracteres centrales son diferentes entre sí.
# Ejemplo: "ABC123CBA" → True.
# Ejemplo: "ABC121CBA" → False.

codigo="ola109alo"
condicion1 = len(codigo) == 9
condicion2 = codigo[:3] == codigo[-3:][::-1]
centro = codigo[3:6]
condicion3 = len(set(centro)) == 3
condiciones = condicion1 + condicion2 + condicion3

if condiciones:
    print(True)
else:
    print(False)

# Martu: Genial!