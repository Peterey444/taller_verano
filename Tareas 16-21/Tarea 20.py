# Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
# - No forman un triángulo válido.
# - Forman un triángulo equilátero.
# - Forman un triángulo isósceles.
# - Forman un triángulo escaleno.
# Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

dato1 = 2
dato2 = 4
dato3 = 4

if dato1 > 0 and dato2 > 0 and dato3 > 0 and(dato1 + dato2 > dato3 and dato1 + dato3 > dato2 and dato2 + dato3 > dato1):
    
    lados = {dato1, dato2, dato3}
    cant_dist = len(lados)
    
    if cant_dist == 1:
        print("Se puede hacer un triángulo equilátero")

    elif cant_dist == 2:
        print("Se puede hacer un triángulo isóceles")

    else:
        print("Se puede hacer un triángulo escaleno")
    
else:
    print("No se puede crear un triángulo")

# Martu: Muy bien!! Te invito a que investigues cómo resolver este ejercicio usando conjuntos!

# Martu: Excelente!! :)