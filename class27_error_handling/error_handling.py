try:
    # Código que puede generar un error
    resultado = 10 / 0
except ZeroDivisionError as error:
    # Manejo del error
    print("Error de división por cero:", error)

try:
    # Código que puede fallar
    resultado = 10 / 0
    assert 1 == 0, "Uno no es igual a cero"
except ZeroDivisionError as error:
    print("Error de división por cero:", error)
except AssertionError as error:
    print("Error de aserción:", error)
"""Es posible capturar varios tipos de errores en un solo bloque try que maneje cada uno de forma distinta. Es importante recordar que en bloque se ejecutará hasta la línea del error, luego, pasará al bloque except que corresponda."""


try:
    # Varios errores bajo un mismo bloque
    resultado = 10 / 0
    assert 1 == 0, "Uno no es igual a cero"
except (ZeroDivisionError, AssertionError) as error:
    print("Se ha producido un error:", error)
