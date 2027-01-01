# 5. *Perro con ficha veterinaria*
# Crear la clase Perro, con los atributos color, nombre, raza, edad y vacunasRecibidas.
# a) Crear el constructor, que recibe color, nombre y raza. La edad arranca en 0 y vacunas arranca como una lista vacía.
# b) Crear el atributo vacunasObligatorias, con la lista ["rabia", "moquillo", "parvovirus"]. 
# ¿Es de clase o de instancia este atributo?
# c) Crear el método etapa(), que devuelve "cachorro" si tiene menos de 1 año, "adulto" si tiene entre 1 y 7, y "mayor" 
# si tiene 8 o más.
# d) Crear el método edadHumana(), que devuelve la edad equivalente en años humanos: el primer año vale 15, 
# el segundo vale 9, y cada uno de los siguientes vale 5. Un perro de 0 años tiene 0 años humanos.
# e) Crear el método felizCumple(), que aumenta la edad en 1. Si con ese cumpleaños cambió de etapa, además imprime un aviso.
# f) Crear el método vacunar(vacuna). Si el perro no tenía esa vacuna, la agrega a su lista y devuelve True. 
# Si ya la tenía, no la repite y devuelve False.
# g) Crear el método vacunasFaltantes(), que devuelve una lista con las vacunas obligatorias que todavía no tiene.
# h) Crear el método mostrar(), que imprime la ficha completa, con este formato:
# Luna (caniche, negro)
# Edad: 3 (29 en años humanos)
# Etapa: adulto
# Le faltan 2 vacunas obligatorias
# Para pensar: ¿Qué pasaría si vacunasRecibidas también fuera de clase?

class Perro:
    def __init__(self, col, nom, raza, edad=0, vacunasRecibidas = None):
        self.color = col
        self.nombre = nom
        self.raza = raza
        self.edad = edad
        self.vacunasRecibidas = vacunasRecibidas if vacunasRecibidas is not None else []
        self.vacunasObligatorias = ["rabia", "moquillo", "parvovirus"] # Este es de instancia
        # BUG (Martu): Vacunas obligatorias debería ser de clase, ya que son estándares para todos los perroes, sin importar 
        # su raza, color, edad, etc.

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
        elif 1 <= self.edad <= 7: # NOTE (Martu): Acá no hace falta preguntar si la edad es mayor o igual a 1, 
            # porque ya lo cubrimos en el if anterior :).
            return "un adulto"
        else:
            return "mayor"

    def felizCumple(self):
        etapa_ant = self.etapa()
        self.edad += 1
        nueva_etapa = self.etapa()
        if nueva_etapa != etapa_ant:
            print(f"¡Feliz cumple {self.nombre}! Pasó de {etapa_ant} a {nueva_etapa}.")

    def vacunar(self, vacuna):
        if vacuna not in self.vacunasRecibidas:
            self.vacunasRecibidas.append(vacuna) # NOTE (Martu): Quizás estaría bueno el uso de los conjuntos, para no tener vacunas repetidas...
            return True
        return False

    def vacFalt(self):
        return [vacuna for vacuna in self.vacunasObligatorias if vacuna not in self.vacunasRecibidas]

    def mostrar(self):
        print(f"Se llama {self.nombre} y es de raza {self.raza}, color {self.color}.")
        print(f"Tiene {self.edad} años, en años humanos, {self.edadHumana()} y es {self.etapa()}")
        print(f"Tiene {self.vacunasRecibidas} vacunas y le faltan {self.vacFalt()}")

perro1 = Perro("Dorado", "Max", "Golden Retriever", 0)
perro1.mostrar()
perro1.felizCumple()
perro1.vacunar("moquillo")
perro1.mostrar()

# Martu: El ejercicio en líneas generales está bien, pero hay que pulir cosas. Primero, la edad de los perros DEBE empezar en 0, al
# igual que las vacunas recibidas (por cómo estás creando la instancia de Perro, se cumple, pero podría no hacerlo). También, pensá 
# qué ocurriría en caso de que las vacunas recibidas fueran un atributo de clase... :)