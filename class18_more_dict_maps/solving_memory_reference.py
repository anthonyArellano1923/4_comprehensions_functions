items = [
    {
        "product": "camisa",
        "price": 100,
    },
    {"product": "pantalones", "price": 300},
    {"product": "pantalones 2", "price": 200},
]

# Esta función pretende crear una lista de precios en base al diccionario inicial.
prices = list(map(lambda item: item["price"], items))
"""'item' hace referencia a cada elemento del diccionario."""
print(items)
print(prices)

# =====================================================
# Añadir nuevo atributo a cada elemento del diccionario
# =====================================================
"""Se pretende añadir el atributo 'taxes', pero el cálculo del mismo es muy complejo como para plantearlo en una sola línea, es por ello que creamos una función nueva que luego pasaremos como argumento otra ejecución de map.
"""


#
def add_taxes(item):
    new_item = item.copy()
    new_item["taxes"] = new_item["price"] * 0.19
    return new_item


# Creación de función que añade 'taxes'.
new_items = list(map(add_taxes, items))
"""Se pasan como argumento una función tradicional y el diccionario a modificar"""
print(new_items)
"""Map MODIFICA el iterable original. debido a un tema de referencia en memoria"""
print(items)
