# 2. Agregar el atributo hambre, que va a tener un valor entre 0 y 5. 
# 0 es no hambriento, 5 es muy hambriento. Cuando se crea, arranca en nivel 3.
#  Crear un método de instancia alimentar, que reciba una cantidad de comida y disminuya el hambre en esa 
# cantidad. Si el hambre llega a 0, imprimir "Estoy lleno!".

class jugador:
    def __init__(self, hambre = 3):
        self.hambre = hambre
    
    def esperar(self):
        self.hambre = min(5, self.hambre + 1)
    
    def alimentar(self, valor):
        self.hambre = max(0, self.hambre - valor)
        if self.hambre == 0:
            print("Estoy lleno")

Jugador = jugador()

while Jugador.hambre > 0:
    print(f"\nHambre actual: {Jugador.hambre}/5")
    print("1 - Esperar (+1)")
    print("2 - Comer uva (-1)")
    print("3 - Comer manzana (-2)")
    print("0 - Detener")

    opc = input("Elige una opción :")

    if opc == "1":
        Jugador.esperar()
    elif opc == "2":
        Jugador.alimentar(1)
    elif opc == "3":
        Jugador.alimentar(2)
    elif opc == "0":
        break
    else:
        print("Opción no válida.")

# Martu: Rehacer. Este ejercicio debería estar conceptualmente anidado al anterior... :)