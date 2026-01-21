"""
Ejercicio 1: Normalización de Datos (Listas de Strings)
Contexto: Recibes nombres de usuarios de un formulario web, pero algunos escribieron en mayúsculas, otros en minúsculas y con espacios extra. Objetivo: Usar map para dejar todos los nombres capitalizados (Primera mayúscula) y sin espacios laterales.
"""

# INPUT
nombres_sucios = ["  juan ", "PEDRO", "  mArIa  ", "ana"]

# TU TAREA: Aplica map para limpiar
# Pista: Puedes usar un lambda que haga x.strip().capitalize()

nombres_capitalizados = list(map(lambda x: x.strip().capitalize(), nombres_sucios))

print(nombres_sucios, "\n", nombres_capitalizados)

"""
Ejercicio 2: Conversión Técnica (Matemáticas Simples)
Contexto: Tienes una lista de temperaturas de sensores en Celsius y necesitas pasarlas a Fahrenheit para un reporte internacional. Fórmula: (C * 9/5) + 32 Objetivo: Crear una función c_to_f y aplicarla con map."""

# INPUT
temperaturas_c = [0, 25, 100, -5]

c_to_f = list(map(lambda temperature: (temperature * 9 / 5) + 32, temperaturas_c))
print(temperaturas_c, "\n", c_to_f)

"""
Ejercicio 3: Proyección de Datos (Lista de Diccionarios)
Contexto: Tienes una lista de diccionarios que representan empleados. Solo necesitas extraer una lista con los correos electrónicos para enviar un newsletter. Objetivo: Usar map para extraer solo el valor de la clave "email"."""

# INPUT
empleados = [
    {"nombre": "Carlos", "email": "carlos@empresa.com", "id": 1},
    {"nombre": "Diana", "email": "diana@empresa.com", "id": 2},
    {"nombre": "Eduardo", "email": "edu@empresa.com", "id": 3},
]

users_email = list(map(lambda usuario: usuario["email"], empleados))
print(users_email)

users_email_v2 = [user["email"] for user in empleados]
print(users_email_v2)

"""
Ejercicio 4: Cálculo Paralelo (Dos Listas a la vez)
Contexto: Tienes una lista de cantidades de productos y otra lista de precios_unitarios. Necesitas calcular el subtotal de cada línea. Objetivo: Usar map pasándole dos listas para multiplicar elemento con elemento."""

# INPUT
cantidades = [2, 5, 10]
precios = [10.50, 2.00, 0.50]

products_subtotals = list(
    map(lambda amount, price: amount * price, cantidades, precios)
)

print(products_subtotals)
