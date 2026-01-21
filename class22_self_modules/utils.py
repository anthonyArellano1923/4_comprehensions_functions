def get_population():
    """Devuelve una lista de datos guardados."""
    keys = ["col", "bol"]
    values = [300, 400]
    return keys, values


def population_by_country(
    data: list[dict[str, int]], country: str
) -> list[dict[str, int]]:
    """
    Devuelve los países presentes en diccionario 'data' que coincidan con el criterio de búsqueda 'country'.
    Args:
        - data (dict): diccionario de países con el atributo "Country" presente en cada elemento.
        - country (str): país a buscar."""
    result = list(filter(lambda item: item["Country"] == country, data))
    return result


def main():
    countries, populations = get_population()
    object = {
        country: population for country, population in zip(countries, populations)
    }
    print(object)


if __name__ == "__main__":
    main()
