"""Usos de __init__.py
-Declarar paquetes.
-Inicializar variables.
-Importaciones del pquete
"""

from . import modulo_1, modulo_2


"""A través de importar estas funciones en la inicialización del paquete las exponemos a la raíz del proyecto. Por lo cual, se habilita el uso de estas funciones en el archivo principal del proyecto llamándolas tal que pkg.func_1() se ejecuta sin conflictos y sin necesidad de realizar imports larquísimos."""

url = "platzi.com"
"""Si voy al main del proyecto, puedo realizar una llamada a esta variable a través de pkg.url, ya que al importar este paquete, automáticamente se ejecuta el __init__.py del mismo. Entonces, url queda guardado en memoria."""
