"""reduce() toma una lista y la reduce a un valor único, en base a un criterio pasado como argumento. una función. Requeire importación a través de functools.
la sitaxis es functools.reduce()

Sintaxis:
functools.reduce(función, iterable, [inicializador])

Desglose de Argumentos:

  función: Es el motor. Debe aceptar DOS argumentos:

  Argumento 1: El valor acumulado hasta el momento.

  Argumento 2: El nuevo elemento que viene de la lista.

  iterable: La lista, tupla o diccionario que vas a reducir.

[inicializador] (Opcional): El valor con el que quieres que arranque el acumulador (ej. 0 para sumas, 1 para multiplicaciones).
"""

import functools

numbers = [1, 2, 3, 4]


def accum(counter, item):
    print("counter => ", counter)
    print("item => ", item)
    """
    Como se explicó en la sintaxis, se pasan 2 valores. El acumulado y el siguiente valor. Estos son enviados como argumentos por reduce(), counter es el acumulado de reduce e item es el elemento de la lista de la iteración actual."""
    return counter + item


result = functools.reduce(accum, numbers)
"""Se envía la función sin paréntesis, ya que reduce es una HOF (también podríamos enviar una lambda) y el iterable. En este caso, no necesitamos un inicializador."""

print(result)

result_con_lambda = functools.reduce(lambda counter, item: counter + item, numbers, 10)
"""Probamos el método aplicando una lambda, con un inicializador de 10. Es decir, counter parte en 10."""
print(result_con_lambda)
