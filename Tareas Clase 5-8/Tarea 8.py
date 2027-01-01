# 8. *Torneo de robots*
# Crear la clase RobotLucha, con los atributos nombre, tipo ("fuego", "agua" o "planta"), fuerza (valor entre 1 y 10),
# vivo (arranca en True) y victorias (arranca en 0).
# a) Crear estos atributos decidiendo si son de clase o de instancia0:
# fuerzaMaxima, con valor 10.
# bonus, con valor 3.
# ventajas, con el diccionario {"fuego": "planta", "planta": "agua", "agua": "fuego"}. Significa que fuego le gana a 
# planta, planta le gana a agua y agua le gana a fuego.
# b) Crear el constructor, que recibe nombre, tipo y fuerza. Si la fuerza es menor a 1, queda en 1. Si supera la 
# máxima, queda en la máxima.
# c) Crear el método agregarFuerza(valor), que aumenta la fuerza sin superar la máxima. Si el robot no está vivo, 
# no hace nada.
# d) Crear el método poder(otroRobot), que devuelve la fuerza con la que pelea contra ese rival: su fuerza, más el 
# bonus si su tipo le gana al tipo del otro.
# e) Crear el método luchar(otroRobot), que devuelve el robot ganador, con estas reglas:
# Si alguno de los dos no está vivo, o si es el mismo robot, no hay pelea: devuelve None y no cambia nada.
# Gana el que tiene más poder. Al ganador se le resta de su fuerza el poder del perdedor (pero nunca baja de 1) y 
# suma una victoria. El perdedor deja de estar vivo.
# Si tienen el mismo poder, los dos dejan de estar vivos y devuelve None.
# f) Fuera de la clase, crear la función torneo(robots), que recibe una lista de robots. El primero pelea con el 
# segundo, el que gana pelea con el tercero, y así sucesivamente. Después de cada pelea, el ganador recupera 4 de 
# fuerza. Si hay empate, el siguiente robot de la lista ocupa el lugar vacío y espera rival. Devuelve el campeón, o 
# None si no quedó ninguno.
# Para pensar: si después de crear los robots escribo RobotLucha.fuerzaMaxima=20, ¿qué robots cambian? ¿Y si escribo 
# r1.fuerzaMaxima=20?

class RobotLucha:
    fuerzaMaxima = 10 # NOTE (Martu): Muy bien que creaste los atributos de clase para los valores constantes!!!
    bonus = 3
    ventajas = {
        "fuego": "planta",
        "planta": "agua",
        "agua": "fuego"
    }

    def __init__(self, nombre, tipo, fuerza):
        self.nombre = nombre
        self.tipo = tipo
        if fuerza < 1: # NOTE (Martu): Bien!! Yo pondría un método que ya automatize la validación, para no repetir código...
            self.fuerza = 1
        elif fuerza > self.fuerzaMaxima:
            self.fuerza = self.fuerzaMaxima
        else:
            self.fuerza = fuerza
        self.vivo = True
        self.victorias = 0

    def agregarFuerza(self, valor):
        if self.vivo:
            self.fuerza = min(self.fuerza + valor, self.fuerzaMaxima) # BUG (Martu): ¿Qué pasa si el valor es negativo? Podría bajar la 
            # fuerza por debajo de 1... Quizás te convenga tener un método que te mantenga el valor que le pases como argumento dentro de 
            # los márgenes que vos decidas!

    def poder(self, otroRobot):
        if self.ventajas.get(self.tipo) == otroRobot.tipo:
            return self.fuerza + self.bonus
        return self.fuerza

    def luchar(self, otroRobot):
        if not self.vivo or not otroRobot.vivo or self is otroRobot:
            return None

        poder_propio = self.poder(otroRobot)
        poder_rival = otroRobot.poder(self)

        if poder_propio > poder_rival:
            self.fuerza = max(self.fuerza - poder_rival, 1)
            self.victorias += 1
            otroRobot.vivo = False
            return self

        elif poder_rival > poder_propio:
            otroRobot.fuerza = max(otroRobot.fuerza - poder_propio, 1)
            otroRobot.victorias += 1
            self.vivo = False
            return otroRobot

        else:
            self.vivo = False
            otroRobot.vivo = False
            return None

def torneo(robots):
    campeon_actual = None

    for retador in robots:
        if campeon_actual is None:
            if retador.vivo:
                campeon_actual = retador
        else:
            ganador = campeon_actual.luchar(retador)
            if ganador is not None:
                ganador.agregarFuerza(4)
                campeon_actual = ganador
            else:
                campeon_actual = None

    return campeon_actual

r1 = RobotLucha("Flarex", "fuego", 7)
r2 = RobotLucha("Artik", "agua", 6)
r3 = RobotLucha("Mini K22", "planta", 8)

campeon = torneo([r1, r2, r3])
if campeon:
    print(f"Campeón: {campeon.nombre} | Fuerza restante: {campeon.fuerza} | Victorias: {campeon.victorias}")
else:
    print("No quedó ningún robot en pie.")


# Martu: Genial!! Mirar comentarios y agregar reflexión... :)