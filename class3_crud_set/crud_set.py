set_random = {1, 2, 2, 443, 23}

size = len(set_random)
print(size)

print("col" in set_random)
print(2 in set_random)

# Añadiendo elementos con .add()

set_random.add("pe")
print("pe" in set_random)
set_random.add("pe")
print(set_random)

# Añadir otro set con .update()

set_random.update({"ar", "ecu", 234, "pe"})
print(set_random)

# Remover elementos del set. Si el elemento no existe, el programa lanza un error.

set_random.remove("pe")
print(set_random)

# set_random.remove("arg") Error en programa.

# Remocer elementos con .discard() Elimina elemento sin lanzar error si el elemento no existe.

set_random.discard("arg")
print(set_random)

# Limpiar conjunto con .clear()

set_random.clear()
print(set_random)
print(len(set_random))
