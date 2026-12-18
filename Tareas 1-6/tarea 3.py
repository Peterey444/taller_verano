#3. Dada una lista y un elemento, imprimir la lista a partir de ese elemento. 
# Por ejemplo, si la lista es [4, 8, 3, 2, 7, 5] y el elemento es 3, imprimir [3, 2, 7, 5]

# lista=[1, 2, 3, 4, 5, 6, 7] 
# print(f"La lista, a partir del 3 es: {lista[2:]}") 
# (Codigo Viejo)

# Martu: Rehacer! La idea es que no se use un índice fijo, sino que se busque el elemento en la lista y se imprima (tome el slice) a partir de ahí.
# Lo que armaste vos es lo que conocemos como hardcoding: si cambia el elemento o la posición, el código deja de funcionar.

lista=[10, 20, 30, 40, 50, 60, 70, 80, 90]
inicio = lista.index(30)

print(f"La lista, a partir de 30 es: {lista[slice(inicio, None)]}")

# Martu: Está bien resuelto, pero no era necesario hacer la conversión a slice... Con tomar el 
# índice y usarlo directamente en el slicing alcanza (lista[inicio:]).