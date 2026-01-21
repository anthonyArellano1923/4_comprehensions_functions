import random

# Diccionario con ciclo for

dict = {}
for i in range(1, 5):
    dict[i] = i * 2

print(dict)

"""
Sintaxis: {key: value for key in _iterable}
"""

# Con dict comprehesion

dict_v2 = {i: i * 2 for i in range(1, 5)}
print(dict_v2)

# Ejemplo colocando vaores random en los valores
# Con ciclo for

countries = ["col", "mex", "bol", "pe"]
population = {}
for country in countries:
    population[country] = random.randint(1, 100)

print(population)
# con Dict comprehension

population_v2 = {country: random.randint(1, 100) for country in countries}
print(population_v2)

# Dados 2 iterables, es posible asignar a 1 como clave y otro como valor.

names = ["nico", "zule", "santi"]
ages = [12, 56, 98]
# Método .zip(): une 2 listas y retorna un objeto.

print(list(zip(names, ages)))  # (("nico", 12), ("zule", 56), ("santi", 98))

"""
Al parecer este método junta las listas de acuerdo a los índices de las mismas.
"""


new_dict = {name: age for (name, age) in zip(names, ages)}
print(new_dict)
