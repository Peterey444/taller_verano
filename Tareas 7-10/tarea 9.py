# 9. Dada una palabra, imprimir "Longitud válida" si tiene 6 o más caracteres.

palabra1="playa"
palabra2="sombrilla"

if len(palabra1) > 6:
    print(f"{palabra1}: Válida")
else:
    print(f"{palabra1}: Inválida")

if len(palabra2) > 6:
    print(f"{palabra2}: Válida")
else:
    print(f"{palabra2}: Inválida")

palabra1="tiranosaurio"

if len(palabra1) > 6:
    print(f"{palabra1}: Válida")
else:
    print(f"{palabra1}: Inválida")