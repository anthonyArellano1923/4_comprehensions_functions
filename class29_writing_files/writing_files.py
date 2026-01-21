with open("./class29_writing_files/file.txt", "w+") as file:
    """Los open poseen distintos modos de manipulación de archivos, por defecto vienen en lectura o 'r'. Si queremos escribir sobre un archivo, debemos indicar explícitamente que queremos hacerlo con el modo 'w'.
      -'r+' da permisos de lectura y escritura en un archivo.
      -'w+' reemplaza el contenido previo con lo nuevo."""
    for line in file:
        print(line)
    file.write("nuevas cosas en este archivo\n")
    file.write("otra linea\n")
    file.write(" mas linea\n")
