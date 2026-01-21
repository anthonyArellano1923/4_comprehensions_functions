# Definiendo los conjuntos A y B
conjunto_A = {"Colombia", "Bolivia", "México"}
conjunto_B = {"Perú", "Bolivia"}

# Unión utilizando el método union
conjunto_C = conjunto_A.union(conjunto_B)
print(conjunto_C)  # Salida: {"Colombia", "Bolivia", "México", "Perú"}
"""
Unión: junta todos los elementos de un conjunto."""

# Unión utilizando operador
conjunto_C = conjunto_A | conjunto_B
print(conjunto_C)  # Salida: {"Colombia", "Bolivia", "México", "Perú"}

# Intersección utilizando el método intersection
conjunto_C = conjunto_A.intersection(conjunto_B)
print(conjunto_C)  # Salida: {"Bolivia"}

# Intersección utilizando operador
conjunto_C = conjunto_A & conjunto_B
print(conjunto_C)  # Salida: {"Bolivia"}
"""Intersección: elementos comunes entre conjuntos."""


# Diferencia utilizando el método difference
conjunto_C = conjunto_A.difference(conjunto_B)
print(conjunto_C)  # Salida: {"Colombia", "México"}

# Diferencia utilizando operador
conjunto_C = conjunto_A - conjunto_B
print(conjunto_C)  # Salida: {"Colombia", "México"}
"""Diferencia: Muestra solo los elementos de a, y elimina los comunes con b."""

# Diferencia simétrica utilizando el método symmetric_difference
conjunto_C = conjunto_A.symmetric_difference(conjunto_B)
print(conjunto_C)  # Salida: {"Colombia", "México", "Perú"}

# Diferencia simétrica utilizando operador
conjunto_C = conjunto_A ^ conjunto_B
print(conjunto_C)  # Salida: {"Colombia", "México", "Perú"}
"""Diferencia simétrica: solo los elementos comunes entre a y b"""
