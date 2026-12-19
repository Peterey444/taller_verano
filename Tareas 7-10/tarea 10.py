# 10. Dado un número entero, imprimir la cantidad de ceros que hay al final del número.

#dato=1010
#print(f"El dato es: {dato}")
#ceros= str(dato).count("0")
#print(f"0's del dato: {ceros}")
#palabra="alcantarilladas"
#a_s= palabra.count("a")
#print(f"{palabra} tiene {a_s} letras a") # ejemplo con string (sin convertir)
#codigo viejo
# Martu: Rehacer. El método count te devuelve la cantidad total de ceros en el número, no solamente los del final. Si yo tuviera el número 
# 1010, count('0') devolvería 2, pero en realidad, tendrías que devolver 1... Un bucle puede ser de gran ayuda acá :)
dato = 102000
fceros = 0
for caracter in str(dato)[::-1]:
    if caracter == "0":
        fceros += 1
    else:
        break

print(f"El dato es: {dato}")
print(f"El dato tiene {fceros} ceros al final")

# Martu: Bien!!