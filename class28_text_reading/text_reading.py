route = "./class28_text_reading/file.txt"
file = open(route)
"""Open es la palabra reservada para la apertura de archivos en python y permite la manipulación de los mismos."""
# print(file.read())
"""read() lee todas las líneas de un archivo."""

# print(file.readline())
"""readline() funciona como un iterador que va leyendo línea a línea del archivo pasando a la siguiente cada vez que es llamada."""
# print(file.readline())
# print(file.readline())
# print(file.readline())

# file.close()
"""Este método cierra el archivo. Si lo ejecutas no sucede nada a la vista pero en el fondo estás liberando espacio en memoria del programa."""
for line in file:
    print(line)
"""El for va imprimiendo linea a línea, ahorrando así espacio en memoria."""

file.close()

with open(route) as file:
    for line in file:
        print(line)
"""En el bloque 'with' no es necesario abrir y cerrar archivo, la manipulación del texto cierra una vez se ejecutan todos los comandos dentro del bloque del with."""
