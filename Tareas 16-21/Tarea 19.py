# Dado un número entero positivo, realizar repetidamente las siguientes operaciones:
# - Si es par, dividirlo por 2.
# - Si es impar, multiplicarlo por 3 y sumarle 1.
# - Terminar cuando el número llegue a 1.
# Imprimir los valores obtenidos y la cantidad de operaciones realizadas.
# Ejemplo para el número 6:
# 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1
# Cantidad de operaciones: 8
import random
dato = random.randint(2, 100)
cantidad = 0
print(dato, end = "-> ")
while dato != 1:
    par = dato % 2 == 0
    if par == True:
        dato = dato // 2
        cantidad += 1
        print(dato, end = "-> ")
    elif par == False:
        dato = dato * 3 + 1
        cantidad += 1
        print(dato, end = "-> ")
print(dato)
print(f"La cantidad de operaciones realizadas fué: {cantidad}")
# Martu: Casi perfecto, te falta agregar la cantidad de operaciones realizadas hasta llegar a 1 :)

# Martu: Muy bien!! Para no repetir cantidad += 1 en ambos casos, podrías ponerlo una sola vez fuera del if/else (puede ser antes o después).