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

sbasquet = set(basquet)
stenis = set(tenis)

distintas = len(sbasquet | stenis)
ambos = len(sbasquet & stenis)
unosolo = len(sbasquet ^ stenis)

print(f"Personas distintas: {distintas}")
print(f"Personas en ambos: {ambos}")
print(f"personas en uno: {unosolo}")

# Martu: Bien!! Como TODO: Te propongo que pruebes resolver este ejercicio sin usar conjuntos, 
# utilizando únicamente listas y bucles... :)