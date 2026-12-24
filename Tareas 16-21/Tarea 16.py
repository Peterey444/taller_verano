# Dada una lista de palabras, generar un diccionario cuyas claves sean las palabras
#  y cuyos valores sean la cantidad de letras.
# Ejemplo:
# ["robot", "sensor", "pala", "motor"]
# Resultado:
# {"robot": 5, "sensor": 6, "pala": 4, "motor": 5}
lista = ["ar", "lata", "ventilar"]
diccionario = {}
for dato in lista:
    diccionario[dato] = len(dato)
print(diccionario)

# Martu: Excelente!!