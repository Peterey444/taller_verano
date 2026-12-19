# 12. Dada una cadena, generar una nueva cadena colocando primero los caracteres de las posiciones pares
#  y luego los de las posiciones impares.

cadena="verano"
# cadena2="sol"
mezclada = cadena[::2] + cadena[1::2]
print(f"La cadena mezclada es: {mezclada}")
# mezclada2= cadena2[::2] + cadena2[1::2]
rehecha = [""] * len(mezclada)
# rehecha2= [""] * len(mezclada2)
print(f"La cadena es: {cadena}")
# print(f"La cadena2 es: {cadena2}")
# print(f"La cadena con las posiciones especificadas queda así: {mezclada}")
# print(f"La cadena2 con las posiciones especificadas queda así: {mezclada2}")
print("Rehaciendo cadenas...")
rehecha[::2], rehecha[1::2] = mezclada[:(len(mezclada)+1)//2], mezclada[(len(mezclada)+1)//2:]
# rehecha2[::2], rehecha2[1::2] = mezclada2[:(len(mezclada2)+1)//2], mezclada2[(len(mezclada2)+1)//2:]
print(f"cadena: {''.join(rehecha)}")
# print(f"cadena2: {''.join(rehecha2)}")

# Martu: Muy bien resuelto! No hace falta que hagas soluciones dobles en los ejercicios, puede 
# llegar a ser bastante confuso... Creo que lo más valioso del ejercicio es que entiendas
# que la asignación de elementos en la línea 16 funciona de manera simultánea (cosa que
# podrías resolver con un bucle for).

