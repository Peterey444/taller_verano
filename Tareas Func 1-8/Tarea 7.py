# 7. Dado un número M y una lista con varios diccionarios de la forma 
# {"prod": "manzana", "pre":5.5}, devolver una lista con los M productos más caros.
#  2, [{"prod":"pan", "pre": 100}, {"prod":"arroz", "pre": 50}, {"prod":"leche", "pre": 90}, 
# {"prod":"carne", "pre": 300}]->[{"prod":"pan", "pre": 100}, {"prod":"carne", "pre": 300}]

def prod_caros(lis_prod, M):
    ord = sorted(lis_prod, key=lambda item: item ["pre"], reverse=True)
    return ord[:M]

prod = [
    {"prod": "manzana", "pre": 900},
    {"prod": "banana", "pre": 300},
    {"prod": "pera", "pre": 800},
    {"prod": "palta", "pre": 1200},
    {"prod": "calabaza", "pre": 1600}
]
print(f"Los productos son: {prod}")
print(f"Los más caros son: {prod_caros(prod, 2)}")