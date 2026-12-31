# 3. Crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. 
# Crear un método que calcule el área. Crear un método que calcule el perímetro.

import math

class Círculo:
    def __init__(self, radio):
        self.radio = radio

    def perim(self):
        return 2 * math.pi * self.radio

    def area(self):
        return math.pi * (self.radio ** 2)

c1 = Círculo(5)

print(f"Perímetro: {c1.perim():.2f}")
print(f"Área: {c1.area():.2f}")

# Martu: Excelente!