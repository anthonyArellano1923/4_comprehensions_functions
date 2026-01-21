def increment(x):
    return x + 1


increment_v2 = lambda x: x + 1


# High order function recibe como parámetros datos y funciones.
def high_ord_func(x, func):
    return x + func(x)


# HOF con lambda. Los parámetros de entrada siguen siendo un dato y una función.
high_ord_func_v2 = lambda x, func: x + func(x)

"""
Recuerda solo enviar la función como parámetro, la HOF se encargará del uso que le dará a esa función. Por esa razón se envía como argumento sin los paréntesis."""
result = high_ord_func(2, increment)
# 2 + (2 + 1) = 5
print(result)

"""Acá tenemos un ejemplo de HOF implementando la sintaxis de lambdas."""
result = high_ord_func_v2(2, increment_v2)
print(result)  # 2 + (2 + 2) = 6

"""En este caso, usamos una lambda como HOF y se le pasa como argumento otra lambda directamente como argumento, evitando así la definición de esta usando una variable."""
result = high_ord_func_v2(2, lambda x: x + 2)
print(result)  # 2 + (2 + 2) = 6

"""Se cambia la operación, para demostrar la flexibilidad de las lambdas"""

## change
result = high_ord_func_v2(2, lambda x: x * 5)
print(result)  # 2 + 2 * 5 = 12
