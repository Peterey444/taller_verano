# El programa genera un número secreto entre 1 y 100. 
# import random # poner esta línea al principio para importar la librería de generación de números aleatorios.
# nume=random.randint(1, 100) # Esta línea genera un número aleatorio entre 1 y 100, curiosamente, incluido el 100!
# El usuario debe intentar adivinarlo ingresando números.
# Después de cada intento, el programa debe indicar si el número secreto es mayor o menor que el ingresado.
# Cuando el usuario acierta, debe felicitarlo e imprimir la cantidad de intentos realizados.
# if num_elegido == num:
# int(input("Inserte un número"))
import random
num = random.randint(1, 100)
num_elegido = 0
intentos = 0

while num_elegido != num:
    num_elegido = int(input("Inserte un número"))
    intentos += 1
    if num < num_elegido:
        print("El número es menor")
    elif num > num_elegido:
        print("El número es mayor")
    else:
        print(f"¡¡¡Felicidades, hallaste el número secreto!!! Lo hiciste en: {intentos} intentos")

# Martu: Genial!