# 4. Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un .
# "esto es ejemplo"->"Esto es ejemplo."
def cad_correc(cad):
    cad = cad.capitalize()
    if not cad.endswith("."):
        cad += "."
    return cad

cadena_mal = "              hola                "
print(f"{cadena_mal} está mal")
print(f"{cad_correc(cadena_mal)} está bien")

# Martu: Excelente!