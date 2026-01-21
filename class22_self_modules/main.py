import utils

keys, values = (
    utils.get_population()
)  # Como el método .get_population() está en utils, lo llamamos desde el módulo importado.
print(keys, values)

data = [
    {"Country": "Colombia", "Population": 500},
    {"Country": "Bolivia", "Population": 300},
]  # Datos de paises guardados.

country = input(
    "Type Country => "
)  # Solicita al usuario un país para mostar información.

result = utils.population_by_country(data, country)
print(result)
