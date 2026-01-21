"""
Iteradores!
  Un iterable es un objeto que permite recorrer sus elementos uno a uno.
  Un iterador es un objeto que permite recorrer un iterable de forma manual. A través de la función iter(), podemos convertir cualquier objeto iterable en un iterador. A continuación, un ejemplo de cómo funciona
"""

for i in range(1, 10):
    print(i)
"""El ciclo for es un iterador automático. Imprime su siguiente valor inmediatamente."""

my_iter = iter(range(1, 4))
print(my_iter)
print(next(my_iter))
"""La función next() en Python se utiliza para obtener el siguiente valor de un iterable."""

print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
"""
StopIteration: Este error no solo advierte que no hay más valores para iterar, sino que nos enseña la importancia de manejar adecuadamente nuestras iteraciones y excepciones."""

"""
Los iteradores nos ofrecen el manejo de grandes volúmenes de datos de manera controlada debido a que la lectura elemento a elemento nos permite el ahorro de RAM al no tener que manejar el volumen entero, sino que vamos leyendo la información paso a paso con el uso de next()."""
