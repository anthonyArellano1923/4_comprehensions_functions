TICKET-005: Calculadora de ROI de Campañas
==========================================

Contexto:
Marketing necesita calcular el Retorno de Inversión (ROI) de varias campañas.
La fórmula básica es: (Ingresos - Inversión) / Inversión.

Misión:
Crear una función robusta `calcular_roi(ingreso, inversion)` que maneje errores matemáticos.

Requerimientos:
1. La función debe aceptar dos floats.
2. Si `inversion` es 0, la función NO debe explotar con `ZeroDivisionError`, debe retornar 0 o None y un mensaje de error.
3. Usar parámetros por defecto: si no se pasa inversión, asumir inversión=1000 (presupuesto mínimo standard).

Ejercicio:
- Crea un script `main.py` donde pruebes tu función con estos casos:
    - Ingreso: 5000, Inversión: 1000
    - Ingreso: 200, Inversión: 0
    - Ingreso: 3000 (usando default inversión)

Output Esperado (Consola):
- Prints con los resultados del ROI (ej: "ROI: 4.0" o "400%")

Pistas:
- Usa `try-except` para capturar la división por cero si quieres ser elegante, o un `if inversion == 0`.
