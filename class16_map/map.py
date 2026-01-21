# Función para guardar una lista con los duplicados de otra.
numbers = [1, 2, 3, 4]
numbers_v2 = []

for i in numbers:
    numbers_v2.append(i * 2)

print(numbers)
print(numbers_v2)

# Ahora, usaremos map() para hacer exactamente lo mismo.
numbers_v3 = list(map(lambda i: i * 2, numbers))
"""
map() es una HOF que recibe una función que transforma datos. Recibe una función y una fuente de datos ITERABLE? a transformar. map() retorna un objeto de tipo map."""

print(numbers_v3)  # [2, 4, 6, 8]

# Suma de listas con map()
numbers_1 = [1, 2, 3, 4]
numbers_2 = [5, 6, 7]

print(numbers_1)
print(numbers_2)
result = list(map(lambda x, y: x + y, numbers_1, numbers_2))

"""Acá podemos observar que los iterables tinen tamaños distintos. map lo que hará será ejecutar su código hasta el final del iterable más pequeño."""
print(result)
