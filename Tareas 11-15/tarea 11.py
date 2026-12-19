# 11. Dada una lista y un número entero positivo N, 
# desplazar los primeros N elementos al final de la lista.
#  El valor de N es menor a la longitud de la lista.
# Ejemplo: [10, 20, 30, 40, 50], N = 3 → [40, 50, 10, 20, 30]
lista=[100, 200, 300, 400, 500]
print(f"La lista es: {lista}")
N=1
lista2= lista[N:] + lista[:N]

print(f"La lista con N datos corridos es: {lista2}")

# Martu: Perfecto!