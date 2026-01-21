# print(0 / 0)
"""Esto genera una Excepción llamada ZeroDivisionError."""

# print(result)
print("Hola")

"""
Los errores hacen que el programa detenga su ejecución."""

suma = lambda x, y: x + y
assert suma(2, 2) == 4
"""
Assert es una verificación:
assert es una herramienta de depuración (debugging) que verifica si una condición se cumple; si la condición es falsa, el programa detiene su ejecución inmediatamente lanzando un error de tipo AssertionError.
"""
print("Hola 2")

age = 10
if age < 18:
    raise Exception("No se permiten menores de edad")
"""raise es una palabra reservada que lanza una excepción manual que se adaptará a los requerimientos de negocio. Tu controlas qué genera un error más allá de los que existen en el lenguaje de programación."""

print("Hola 2")
