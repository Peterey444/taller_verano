# 1. Crear la clase Perro, con los atributos color, nombre, edad, raza.
# Crear el constructor que recibe color, nombre y raza. La edad por defecto es 0.
# Crear un método que imprima todos los atributos.
# Crear un método de instancia felizCumple, que aumenta la edad en 1.

class Perro:
    def __init__(self, col, nom, raza, edad = 0):
        self.edad = edad
        self.col = col
        self.nom = nom
        self.raza = raza

    def felizCumple(self):
        self.edad += 1

perro1 = Perro("Negro", "Facu", "Rottweiler", 0) # NOTE (Martu): Al ya poner edad = 0 en el constructor, podrías no pasar el argumento, porque
                                                    # ya tiene un valor por defecto.
print(f"Datos del perro: Color: {perro1.col}, Nombre: {perro1.nom}, Raza: {perro1.raza}, Edad: {perro1.edad}")
perro1.felizCumple()
print(f"¡¡¡Facu cumplió años!!! Ahora tiene {perro1.edad} años")
perro1.felizCumple()
print(f"¡¡¡Facu cumplió años!!! Ahora tiene {perro1.edad} años")

# Martu: Bien!! Te faltó agregar un método que imprima todos los atributos del perro.