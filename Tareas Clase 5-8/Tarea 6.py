# 6. *Perros que comen, juegan y duermen*
# Continuar con la clase Perro del ejercicio 5 (pero hacerlo en otro archivo!).
# a) Agregar dos atributos con valores entre 0 y 5: hambre, que arranca en 3 (0 es no hambriento, 5 es muy hambriento)
# , y energia, que arranca en 5. Ninguno puede salirse de ese rango en ningún momento.
# b) Crear el método alimentar(cantidad), que disminuye el hambre en esa cantidad y devuelve la comida que sobró. 
# Si el hambre queda en 0, imprime el nombre y "Estoy lleno!".
# c) Crear el método puedeJugar(), que devuelve True si tiene al menos 2 de energía y su hambre es menor a 5. Si no, 
# devuelve False.
# d) Crear el método jugar(otroPerro). Si los dos pueden jugar, cada uno pierde 2 de energía y suma 1 de hambre, y el
#  método devuelve True. Si alguno no puede, o si es el mismo perro, no cambia nada y devuelve False.
# e) Crear el método dormir(), que lleva la energía a 5 y suma 1 de hambre.
# f) Fuera de la clase, crear la función repartirComida(perros, porciones), que recibe una lista de perros y una 
# cantidad de porciones. Las reparte de a una, siempre al perro que tenga más hambre en ese momento (si hay empate, 
# al que está primero en la lista). Termina cuando no quedan porciones o cuando nadie tiene hambre, y devuelve las 
# porciones que sobraron.

class Perro:
    def __init__(self, col, nom, raza, edad=0, vacunasRecibidas=None):
        self.color = col
        self.nombre = nom
        self.raza = raza
        self.edad = edad
        self.hambre = 3
        self.energia = 5
        self.vacunasRecibidas = vacunasRecibidas if vacunasRecibidas is not None else []
        self.vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def edadHumana(self):
        año_hum = 0
        for año in range(1, self.edad + 1):
            if año == 1:
                año_hum += 15
            elif año == 2:
                año_hum += 9
            else:
                año_hum += 5
        return año_hum

    def etapa(self):
        if self.edad < 1:
            return "un cachorro"
        elif 1 <= self.edad <= 7:
            return "un adulto"
        else:
            return "mayor"

    def felizCumple(self):
        etapa_ant = self.etapa()
        self.edad += 1
        nueva_etapa = self.etapa()
        if nueva_etapa != etapa_ant:
            print(f"¡Feliz cumple {self.nombre}! Pasó de {etapa_ant} a {nueva_etapa}.")

    def alimentar(self, cant):
        ham_ant = self.hambre
        self.hambre = max(ham_ant - cant, 0)
        if self.hambre == 0:
            print(f"{self.nombre} Estoy lleno!")
        return max(cant - ham_ant, 0)

    def puedeJugar(self):
        return self.energia >= 2 and self.hambre < 5

    def jugar(self, otroPerro):
        if self is not otroPerro and self.puedeJugar() and otroPerro.puedeJugar():
            self.energia = max(self.energia - 2, 0)
            self.hambre = min(self.hambre + 1, 5)
            otroPerro.energia = max(otroPerro.energia - 2, 0)
            otroPerro.hambre = min(otroPerro.hambre + 1, 5)
            return True
        return False

    def jugarSolo(self): # NOTE (Martu): Este método no se está usando, pero es bastante útil!!! Implementalo!
        if self.puedeJugar():
            self.energia = max(self.energia - 2, 0)
            self.hambre = min(self.hambre + 1, 5)
            return True
        return False


    def dormir(self):
        self.energia = 5
        self.hambre = min(self.hambre + 1, 5)

    def vacunar(self, vacuna):
        if vacuna not in self.vacunasRecibidas:
            self.vacunasRecibidas.append(vacuna)
            return True
        return False

    def vacFalt(self):
        return [vacuna for vacuna in self.vacunasObligatorias if vacuna not in self.vacunasRecibidas]

    def mostrar(self):
        print(f"Se llama {self.nombre} y es de raza {self.raza}, color {self.color}.")
        print(f"Tiene {self.edad} años, en años humanos, {self.edadHumana()} y es {self.etapa()}")
        print(f"Tiene {self.vacunasRecibidas} vacunas y le faltan {self.vacFalt()}")


def repartirComida(perros, porciones):
    print(f"Repartiendo {porciones} porciones de comida entre los perros: {[p.nombre for p in perros]}...")
    while porciones > 0:
        mas_hambriento = None
        for p in perros:
            if p.hambre > 0:
                if mas_hambriento is None or p.hambre > mas_hambriento.hambre:
                    mas_hambriento = p
        if mas_hambriento is None:
            break
        mas_hambriento.alimentar(1)
        print(f"{mas_hambriento.nombre} ha recibido 1 porción de comida.")
        porciones -= 1
    return porciones

perro1 = Perro("Dorado", "Max", "Golden Retriever", 2)
perro2 = Perro("Negro", "Toby", "Labrador", 1)

perro_martu = Perro("Negro", "Rocco", "Schnauzer", 0)
print(f"Perro Martu -> Energía: {perro_martu.energia}, Hambre: {perro_martu.hambre}")

for i in range (2):
    perro_martu.jugarSolo()

print(f"Perro Martu -> Energía: {perro_martu.energia}, Hambre: {perro_martu.hambre}")

perro1.mostrar()
perro1.felizCumple()
perro1.vacunar("moquillo")

print("¿Pudieron jugar?:", perro1.jugar(perro2))
print("¿Juega consigo mismo?:", perro1.jugar(perro1))
sobrante = repartirComida([perro1, perro2, perro_martu], 10)
print("Porciones que sobraron:", sobrante)

print(f"Perro Martu -> Energía: {perro_martu.energia}, Hambre: {perro_martu.hambre}")

perro1.dormir()
print(f"Después de dormir -> Energía: {perro1.energia}, Hambre: {perro1.hambre}")

perro1 = Perro("Dorado", "Max", "Golden Retriever", 2)
perro2 = Perro("Negro", "Toby", "Labrador", 1)

# Martu: Muy bien!! Prestar atención a las pequeñas correcciones o sugerencias comentadas!! :)