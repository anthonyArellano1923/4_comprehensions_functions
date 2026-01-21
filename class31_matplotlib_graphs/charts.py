import matplotlib.pyplot as plt

"""Para usar la librería hay que importarlo, pero no está incluído en python. 'plt' es el alias que se le asigna a la librería en este archivo."""


def generate_bar_chart(labels, values):
    """Esta función genera un gráfico de barras."""
    fig, ax = plt.subplots()
    """
    La función plt.subplots() crea dos cosas al mismo tiempo y las devuelve como una tupla, la cual desempaquetas en dos variables:
        -fig (Figure): Es el contenedor de nivel superior. Imagínalo como el lienzo o el marco del cuadro. Controla aspectos globales como el tamaño de la imagen, el color de fondo y si se guarda en un archivo.
        -ax (Axes): Es el área de dibujo propiamente dicha (el plano cartesiano). Es donde defines los datos, las etiquetas de los ejes ($x$, $y$), los títulos y el tipo de gráfico (líneas, barras, etc.)."""

    ax.bar(labels, values)
    """
    El método ax.bar(labels, values) se utiliza para crear un gráfico de barras verticales dentro del objeto de ejes (ax) que definiste previamente. Es la herramienta estándar para comparar magnitudes entre diferentes categorías.

    Explicación de los Parámetros
        -labels (Eje X): Es una lista o iterable que contiene los nombres de las categorías. En tu caso, aquí irían los nombres de los países.
        -values (Eje Y): Es una lista o iterable con los valores numéricos asociados a cada categoría (ej. la población o porcentajes)."""

    plt.show()


def generate_pie_chart(labels, values):
    """Esta función genera un gráfico tipo pie."""
    fig, ax = plt.subplots()
    ax.pie(values, labels=labels)
    """
    Este método dibuja las "tajadas" del pastel basándose en proporciones numéricas.

        -values: Es la lista de datos numéricos (ej. los porcentajes de población). Matplotlib sumará automáticamente todos los valores y calculará qué fracción del círculo le corresponde a cada uno.

        -labels=labels: Asigna los nombres (ej. los nombres de los países) a cada tajada. Es un parámetro nombrado porque ax.pie acepta muchos argumentos opcionales; al especificarlo, aseguras que los textos aparezcan junto a sus respectivos sectores."""

    ax.axis("equal")
    """
    Esta es una línea de control de aspecto crucial para la precisión visual.El Problema: Por defecto, Matplotlib intenta llenar el área del gráfico (que suele ser rectangular). Si no usas esta línea, tu gráfico de pastel podría verse como una elipse o un "huevo" aplastado dependiendo del tamaño de la ventana.La Solución: Al establecer el eje como "equal", fuerzas a que la escala de los ejes $x$ e $y$ sea idéntica. Esto garantiza que el círculo sea un círculo perfecto, lo cual es fundamental para una representación de datos profesional y sin distorsiones.
    """
    plt.show()


if __name__ == "__main__":
    labels = ["a", "b", "c"]
    values = [10, 40, 800]

    generate_bar_chart(labels, values)
    generate_pie_chart(labels, values)
