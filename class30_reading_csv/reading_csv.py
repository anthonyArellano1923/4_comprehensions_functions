import csv

"""Módulo de python para manejo de CSV."""


def read_csv(path):
    with open(path, "r") as csvfile:
        """En este caso, solo leeremos el archivo a trabajar."""
        reader = csv.reader(csvfile, delimiter=",")
        """Los datos en un CSV pueden venir separados por ',' o ';'. delimiter le dice a python cómo se separan los datos en el CSV."""
        """csv.reader() crea un iterador con los datos contenidos en el archivo leido."""
        header = next(reader)
        """Para obtener la primera fila del iterador, que es donde está el header de la tabla, usamos next() para iniciar así el recorrido por el objeto."""

        data = []
        """La idea de este programa es devolver un objeto que contenga diccionarios por cada país representando la información de la tabla en pares clave-valor. Pasando de una tabla .csv a un objeto de python."""
        for row in reader:
            iterable = zip(header, row)
            """Recordemos que el método zip crea una lista de tuplas que une los elementos de 2 listas según su índice (list1[0], list2[0]). De esta manera unimos la lista de elementos del encabezado con su valor correspondiente a cada fila del csv."""
            country_dict = {key: value for key, value in iterable}
            """Crea un diccinario usando dict comprehension transfomando de tupla a dict cada fila."""
            data.append(country_dict)
        return data


if __name__ == "__main__":
    data = read_csv("./class30_reading_csv/world_population.csv")
    print(data[3])
