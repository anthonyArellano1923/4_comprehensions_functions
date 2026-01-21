"""
El método filter() retorna un iterable con los elementos de una lista que cumplan con condiciones establecidas en una función pasada como argumento."""

numbers = [1, 2, 3, 4, 5]
# Fucnión que retorna solo los elementos pares del iterable original

new_numbers = list(filter(lambda x: x % 2 == 0, numbers))
"""filter(), como map(), devuelve un iterable que requiere transformar a lista. Filter no modifica la lista original.
"""
print(new_numbers)
print(numbers)
