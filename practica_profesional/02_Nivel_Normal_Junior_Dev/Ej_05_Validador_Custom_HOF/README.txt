TICKET-105: Validador de Contraseñas (High Order Functions)
=============================================================

Contexto:
El equipo de seguridad quiere cambiar las reglas de contraseñas dinámicamente (ej. hoy piden números, mañana símbolos).
Necesitamos una función validadora que acepte *la lógica de validación* como argumento.

Misión:
Crear una función `validar(password, funcion_regla)` que devuelva True/False.

Requerimientos:
1. Define 2 funciones pequeñas de reglas:
   - `tiene_numero(txt)`: True si hay algún dígito.
   - `tiene_mayuscula(txt)`: True si hay alguna mayúscula.
2. Crea la función principal `validar` que reciba un string y una función.
3. Prueba tu validador pasando las distintas reglas.

Ejercicio (main.py):
pass1 = "hola123"
print(validar(pass1, tiene_numero))   # Debe ser True
print(validar(pass1, tiene_mayuscula)) # Debe ser False

Pistas:
- En Python, las funciones son ciudadanos de primera clase, puedes pasarlas como variables.
