import sys
import time  # Manejo de horas y fechas.
import collections  # Manejo de listas.
import re  # Módulo de Expresiones regulares.


print(sys.path)  # Nos indica la ruta de este archivo.
"""El módulo sys nos ayuda a entender las rutas de los archivos en los cuales estamos trabajando y ocuparlas dentro del código, además del sistema operativo."""


text = "Mi numero de telefono es 311 123 121, el codigo del pais es 57, mi numero de la suerte 3"
result = re.findall("[0-9]+", text)
"""Esta línea de código indica que con el método findall() se buscarán todos los números presentes en la string text. Las expresiones regulares tienen su propia sintaxis, por lo cual, simplemente ejecutamos el código. Al parecer, para encontrar todos los números presentes en un str la sintaxis debe ser ' "[0-9]+" ' """
print(result)


timestamp = time.time()
print(
    timestamp
)  # Imprime la representqación de la hora actual en un lenguaje entendible para el computador (Unix).

local = (
    time.localtime()
)  # Obtiene la hora local presente en la máquina donde se ejecuta el código.

result_2 = time.asctime(local)  # Transforma a un formato asci, para facilitar lectura.
print(local)
print(result_2)


numbers = [1, 1, 2, 1, 2, 1, 4, 5, 3, 3, 21]
counter = collections.Counter(
    numbers
)  # Esta función lleva un conteo de las frecuencia de cada elemento de una lista. Devuelve un objeo con la frecuencia de cada elemento
print(counter)
