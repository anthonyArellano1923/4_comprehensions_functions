set_coutries = {"Col", "Mex", "Bol"}

print(type(set_coutries))
print(set_coutries)

set_numbers = {1, 2, 2, 443, 23}
print(set_numbers)

set_types = {True, "hola", 1, 2000}
print(set_types)


# Transformaciones de un iterable a Set

set_from_str = set("Hola")
print(set_types)

numbers = [1, 2, 2, 3, 4, 4, 5, 5, 6, 7]
set_from_list = set(numbers)
print(set_from_list)

# Transformaciones de set a otro iterable.

unique_numbers_list = list(set_from_list)
print(unique_numbers_list)
