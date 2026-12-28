# 3. Dado un conjunto de números, y un número aparte, devolver cuál es el número del conjunto más cercano
# al dado. {4,6,12,15,22}, 9->6 (podría haber devuelto 12 también)

def mas_cerc(conj, obj):
    cerc = conj[0]
    men_dist = abs(conj[0] - obj)

    for num in conj: # NOTE (Martu): Como tu diferencia inicial es con el elemento 0, podrías empezar el bucle for desde el segundo elemento!
        if abs(num - obj) < men_dist:
            men_dist = abs(num - obj)
            cerc = num

    return cerc
nume = 15
print (f"El número más cercano a {nume} es: {mas_cerc([4, 8, 13, 23, 30], nume)}")

# Martu: Muy bien!!