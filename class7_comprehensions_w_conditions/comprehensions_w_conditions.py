import random

countries = ["col", "mex", "bol", "pe"]


"""
Se genera un dict que asigna de forma aleatoria población a cada país de la lista countries
"""
population_v2 = {country: random.randint(1, 100) for country in countries}


print(population_v2)
"""
En base al dict creado se crea uno nuevo dondo solo se añaden aquellos paises que cumplamn con la condición.
"""
result = {
    country: population
    for (
        country,
        population,
    ) in population_v2.items()  # El método items separa en diccionario en 2 valores los cuales el primero se asigna a la variable 1 (country) y el segundo a la variable 2(population).
    if population > 50
}
print(result)


# Dict comprehension en base a un iterable de tipo str

text = "Hola, soy Nicolas"
unique = {
    c: c.upper() for c in text if c in "aeiou"
}  # La condición es que c esté en el iterable "aeiou", es decir, vocales.
print(
    unique
)  # Genera un dict con los vocales de la frase como llave y su mayúscula como valor

"""Reto: Guarda como llaves las vocales y como valor"""

letter_counter = {}

for letter in text:
    if letter in "aeiou" and letter not in letter_counter:
        letter_counter[letter] = 1
    elif letter in "aeiou" and letter in letter_counter:
        letter_counter[letter] += 1

print(letter_counter)
