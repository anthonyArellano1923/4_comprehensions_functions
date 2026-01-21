"""Sintaxis
[element for element in iterable]
      |             |
Elemento nuevo      |
                    |
                Iterable desde donde se extraen los datos.
"""

# Creación de una lista con sinaxis básica

numbers = []

for element in range(1, 11):
    numbers.append(element)

print(numbers)

# Creación básica de una lista usando List Comprehension
numbers_lc = [i for i in range(1, 11)]
print(numbers_lc)  # Imprime: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Multiplicar los elementos por 2

numbers = []

for element in range(1, 11):
    numbers.append(element * 2)

print(numbers)

# Con list comprehension

numbers_lc = [i * 2 for i in range(1, 11)]
print(numbers_lc)  # Imprime: [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

# Filtrar e incluir solo números pares, multiplicados por 2

numbers = []
for element in range(1, 101):
    if element % 2 == 0:
        numbers.append(element * 2)

print(numbers)

numbers_lc = [i * 2 for i in range(1, 101) if i % 2 == 0]
print(numbers_lc)  # Imprime una lista de números pares, cada uno multiplicado por 2
