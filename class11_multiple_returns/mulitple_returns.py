# Cálculo de volumen sin parámetros prestablecidos.


def volumen(length, width, depth):
    return length * width * depth


# Cálculo de volumen con parámetro predefinidos. Por defecto.
def volumen_v2(length=1, width=1, depth=1):
    return length * width * depth


# Cálculo de diferentes variables
def volumen_v3(length, width, depth):
    calculated_volume = length * width * depth
    return calculated_volume, width, "hola"


"""
El retorno múltiple devuelve una tupla.
"""


result = volumen(10, 20, 3)
print(result)


result = volumen_v2(width=10)
print(result)


result = volumen_v3(10, 20, 3)
print(result)  # Output: (600, 20, 'hola')
"""
Impresión individual: se accede a cada valor de la tupla por índice."""
print(result[0])
print(result[1])
print(result[2])
