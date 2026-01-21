import utils
import read_csv
import charts


def run():
    data = read_csv.read_csv("data.csv")
    data = list(filter(lambda item: item["Continent"] == "South America", data))

    countries = list(map(lambda x: x["Country"], data))
    percentages = list(map(lambda x: x["World Population Percentage"], data))
    charts.generate_pie_chart(countries, percentages)
    """
  country = input('Type Country => ')

  result = utils.population_by_country(data, country)

  if len(result) > 0:
    country = result[0]
    labels, values = utils.get_population(country)
    charts.generate_bar_chart(labels, values)
  """
    return data


if __name__ == "__main__":
    run()

"""Todos los archivos se pueden ejecutar como módulo o como script. Cuando quermos ejecutar un archivo directamente como script desde la terminal utlizamos la sintaxis del if de arriba.

if __name__ == "__main__":

Le dice a Python: "Ejecuta el código de abajo SOLO si estoy corriendo este archivo directamente (como script principal), pero IGNÓRALO si alguien me está importando como un módulo."""
