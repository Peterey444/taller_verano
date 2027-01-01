# 4. Crear la clase RobotLucha, con el atributo fuerza (valor entre 1 y 10), y vivo (valor True o False,
#  arranca en True). Crear el constructor que recibe la fuerza. Crear un método agregarFuerza(valor), 
# que aumenta la fuerza en ese valor, no superando 10. Crear el método de instancia luchar(otroRobot), 
# que recibe otro robot y devuelve True o False si ganó el robot que recibió el método, y disminuye su fuerza en el 
# valor de fuerza que tenía el otro robot. El robot que pierde pasa su atributo vivo a False.
# r1=RobotLucha(8)
# r2=RobotLucha(6)
# print(r1.fuerza) #8
# print(r2.fuerza) #6
# print(r1.luchar(r2)) #True
# print(r1.fuerza) #2
# print(r2.vivo) #False
# En los ejercicios siguientes, si viene bien alguno anterior, copiar el código pero hacerlo en un .py nuevo con 
# el nro de ejercicio de Clases.

class robotLucha: # NOTE (Martu): Agregale una mayúscula al nombre de la clase!
    def __init__(self, fuerza):
        self.fuerza = fuerza
        self.vivo = True

    def agregarFuerza(self, valor):
        self.fuerza = min(self.fuerza + valor, 10)

    def luchar(self, otroRobot):
        if not self.vivo or not otroRobot.vivo:
            return False

        if self.fuerza > otroRobot.fuerza:
            otroRobot.vivo = False
            self.fuerza -= otroRobot.fuerza
            return True
        else:
            self.vivo = False
            otroRobot.fuerza -= self.fuerza
            return False

rob1 = robotLucha(7)
rob2 = robotLucha(4)
rob3 = robotLucha(5)

print(f"Atributos: Robot 1: {rob1.fuerza} Robot 2: {rob2.fuerza} Robot 3: {rob3.fuerza}")
print(f"Pelea entre el Robot 1 y el Robot 2: {rob1.luchar(rob2)}, el Robot 2 sigue en pie? {rob2.vivo}")
print(f"Robot 1: {rob1.fuerza} Robot 3: {rob3.fuerza}")
rob3.agregarFuerza(3)
print(f"El Robot 3 aumenta su fuerza, ahora tiene {rob3.fuerza}")
print(f"Pelea entre el Robot 1 y el Robot 3: {rob1.luchar(rob3)}, el Robot 1 sigue en pie? {rob1.vivo}")
print(f"¡¡¡El Robot 3 gana con {rob3.fuerza} fuerza restante!!!")

# Martu: Bien!! Podrías también hacer que, en caso de perder, también disminuya su fuerza en la cantidad de fuerza del otro robot.