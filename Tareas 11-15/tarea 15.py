# 15. Un robot explora un terreno representado por un diccionario cuyas claves son tuplas de coordenadas
# (x, y) y cuyos valores indican el contenido de cada posición.
# mapa = {(0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"}
# Dada la posición actual del robot y un desplazamiento (dx, dy):
# - Calcular las coordenadas de destino.
# - Indicar si el destino pertenece a la zona explorada.
# - Indicar si es posible desplazarse hasta allí (la posición debe estar registrada y no contener un obstáculo).
# El programa debe funcionar también cuando el destino no existe en el diccionario, sin generar un error.
mapa = {(0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"}
posicion_act = (1, 0)
desplazamiento = (1, 0)
destino = (posicion_act[0] + desplazamiento[0], posicion_act[1] + desplazamiento[1])
explorado = destino in mapa
cont = mapa.get(destino)
puedeMoverse = explorado and cont != "obstaculo"

print(f"Coordenadas del destino: {destino}")
print(f"¿Esta explorado?: {explorado}")
print(f"¿Desplazamiento posible?: {puedeMoverse}")

# Martu: Excelente!! :)