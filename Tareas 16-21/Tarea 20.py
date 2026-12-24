# Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
# - No forman un triángulo válido.
# - Forman un triángulo equilátero.
# - Forman un triángulo isósceles.
# - Forman un triángulo escaleno.
# Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

dato1 = -3
dato2 = -1
dato3 = -1

if dato1 + dato2 > dato3 and dato1 + dato3 > dato2 and dato2 + dato3 > dato1:
    if dato1 == dato2 == dato3:
        print("Se puede hacer un triángulo equilátero")

    elif dato1 == dato2 or dato1 == dato3 or dato2 == dato3:
        print("Se puede hacer un triángulo isóceles")

    elif dato1 != dato2 != dato3:
        print("Se puede hacer un triángulo escaleno")
    
    else:
        print("No se puede crear un triángulo")

# Martu: Muy bien!! Te invito a que investigues cómo resolver este ejercicio usando conjuntos!