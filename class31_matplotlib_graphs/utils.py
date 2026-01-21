from class31_matplotlib_graphs.read_csv import read_csv


def get_population(country_dict):
    population_dict = {
        "2022": int(country_dict["2022 Population"]),
        "2020": int(country_dict["2020 Population"]),
        "2015": int(country_dict["2015 Population"]),
        "2010": int(country_dict["2010 Population"]),
        "2000": int(country_dict["2000 Population"]),
        "1990": int(country_dict["1990 Population"]),
        "1980": int(country_dict["1980 Population"]),
        "1970": int(country_dict["1970 Population"]),
    }
    labels = population_dict.keys()
    values = population_dict.values()
    return labels, values


def population_by_country(data, country):
    result = list(filter(lambda item: item["Country"] == country, data))
    return result


def get_anual_population(data):
    """Este método recibe directamente una data extaída de un csv convertida a lista de diccionarios por país y retorna una lista de diccionarios con datos de población por año sin nombre de país."""
    raw_data = data

    anual_population = [
        {
            f"{item[:4]}": country[f"{item}"]
            for item in country
            if "Population" in item and "Percentage" not in item
        }
        for country in raw_data
    ]

    print(anual_population)
    return anual_population


# [
#     "country" : {
#         "year" : value
#     }
# ]

if __name__ == "__main__":
    country_data = read_csv("./class31_matplotlib_graphs/data.csv")
    population_per_year = get_anual_population(country_data)
    for country in population_per_year:
        for year in country:
            print(f"{country}: {country[year]}")
        print()
