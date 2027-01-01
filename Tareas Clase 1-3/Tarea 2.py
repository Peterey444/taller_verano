# 2. Agregar el atributo hambre, que va a tener un valor entre 0 y 5. 
# 0 es no hambriento, 5 es muy hambriento. Cuando se crea, arranca en nivel 3.
#  Crear un método de instancia alimentar, que reciba una cantidad de comida y disminuya el hambre en esa 
# cantidad. Si el hambre llega a 0, imprimir "Estoy lleno!".

class Perro:
    def __init__(self, col, nom, raza, edad=0):
        self.edad = edad
        self.col = col
        self.nom = nom
        self.raza = raza
        self.hambre = 3

    def felizCumple(self):
        self.edad += 1

    def imprimir_atributos(self):
        print(f"Color: {self.col}, Nombre: {self.nom}, Raza: {self.raza}, Edad: {self.edad}, Hambre: {self.hambre}/5")

    def esperar(self):
        self.hambre = min(5, self.hambre + 1)

    def alimentar(self, valor):
        self.hambre = max(0, self.hambre - valor)
        if self.hambre == 0:
            print("Estoy lleno!")

perro1 = Perro("Negro", "Facu", "Rottweiler")
perro1.imprimir_atributos()

while perro1.hambre > 0:
    print(f"\nHambre actual de {perro1.nom}: {perro1.hambre}/5")
    print("1 - Esperar (+1 hambre)")
    print("2 - Dar 1 porción (-1 hambre)")
    print("3 - Dar 2 porciones (-2 hambre)")
    print("4 - Cumplir años")
    print("0 - Detener")

    opc = input("Elige una opción: ")

    if opc == "1":
        perro1.esperar()
    elif opc == "2":
        perro1.alimentar(1)
    elif opc == "3":
        perro1.alimentar(2)
    elif opc == "4":
        perro1.felizCumple()
        print(f"¡¡¡{perro1.nom} cumplió años!!! Ahora tiene {perro1.edad} años")
    elif opc == "0":
        break
    else:
        print("Opción no válida.")

# Martu: Rehacer. Este ejercicio debería estar conceptualmente anidado al anterior... :)