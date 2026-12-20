# 12. Dada una cadena, generar una nueva cadena colocando primero los caracteres de las posiciones pares
#  y luego los de las posiciones impares.

cadena="verano"
mezclada = cadena[::2] + cadena[1::2]
rehecha = [""] * len(mezclada)
mitad = (len(mezclada)+1) // 2

print(f"La cadena es: {cadena}")
print(f"La cadena mezclada es: {mezclada}")
print("Rehaciendo cadenas...")

for n in range(mitad):
    rehecha[n * 2] = mezclada[n]
    if n + mitad < len(mezclada):
        rehecha[n * 2 + 1] = mezclada[n + mitad]

print(f"La cadena reconstruida es: {''.join(rehecha)}")

# Martu: Muy bien resuelto! No hace falta que hagas soluciones dobles en los ejercicios, puede 
# llegar a ser bastante confuso... Creo que lo más valioso del ejercicio es que entiendas
# que la asignación de elementos en la línea 16 funciona de manera simultánea (cosa que
# podrías resolver con un bucle for).

# Gonzalo: excelente resolución con el for.