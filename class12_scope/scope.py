price = 100  # global
# result = 200


def increment():
    """
    El price de afuera no entra acá, si intentas ejecutar esta función sin asignar 'price' dentro de la función, arrojará error."""
    price = 200  # Scope local para increment()
    result = price + 10
    print(result)
    return result


print(price)
price_2 = increment()
print(price_2)
# print(result)
