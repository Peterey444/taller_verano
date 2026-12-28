# 6. Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. "Acá tenemos 2 dígitos"->1
def cant_dig(cad):
    cont = 0

    for carac in cad:
        if carac.isdigit():
            cont += 1
    return cont

cade = "Falta poco para 027"
print(f"La cantidad de digitos de '{cade}' es: {cant_dig(cade)}")

# Martu: Perfecto!