# 14. Dadas dos listas con los nombres de los participantes de dos competencias, 
# que pueden contener nombres repetidos, determinar:
# - Cuántas personas distintas participaron en total.
# - Cuántas participaron en ambas competencias.
# - Cuántas participaron en una sola competencia.
# Ejemplo:
# soccer = ["Ana", "Juan", "Pedro", "Ana"]
# rescue = ["Pedro", "Lucía", "Ana", "Sofía"]
# Resultado: 5 en total, 2 en ambas y 3 en una sola.

basquet = ["Mateo", "Valentín", "Valentín", "Martina", "Sofía", "Lucas", "Camila", "Tomás"]
tenis = ["Nicolás", "Lucía", "Julieta", "Sofía", "Lucas", "Camila", "Tomás"]

l_dist = []
for persona in basquet + tenis:
    if persona not in l_dist:
        l_dist.append(persona)

l_ambos = []
for persona in basquet + tenis:
    if persona in basquet and persona in tenis and persona not in l_ambos:
        l_ambos.append(persona)

l_unosolo = []
for persona in l_dist:
    if persona not in l_ambos:
        l_unosolo.append(persona)
print(f"Personas distintas: {len(l_dist)}")
print(f"Personas en ambos: {len(l_ambos)}")
print(f"personas en uno: {len(l_unosolo)}")

# Martu: Bien!! Como TODO: Te propongo que pruebes resolver este ejercicio sin usar conjuntos, 
# utilizando únicamente listas y bucles... :)

# Gonzalo: magnífico!!!