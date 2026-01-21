# Incremento en 1 de manera tradicional.
def increment(x):
    return x + 1


# Incremento con lambda
increment_v2 = lambda x: x + 1

result = increment(10)
print(11)

result = increment_v2(20)
print(result)

full_name = lambda name, last_name: f"Full name is {name.title()} {last_name.title()}"

text = full_name("nicolas", "perez casas")
print(text)
