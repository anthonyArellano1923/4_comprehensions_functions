TICKET-305: Analytics de JSON Complejo (Nested Data)
======================================================

Contexto:
Recibimos un dump de Firebase/Mongo con estructura anidada y listas dentro de diccionarios dentro de listas.
Necesitamos extraer métricas específicas usando programación funcional avanzada.

Misión:
Calcular el "Gasto Total por Categoría" de todos los usuarios.

Requerimientos:
1. Leer `analytics.json`.
2. Estructura: List [ Users { orders: List [ Items { price, category } ] } ]
3. Usar `reduce`, `map` y `filter` (o comprehensions complejas) para aplanar y sumar.
4. Resultado esperado: `{'Electronics': 5000, 'Fashion': 200, ...}`

Input (analytics.json):
(Se provee estructura anidada profunda)

Pistas:
- Primero intenta obtener una lista plana de todos los items comprados por todos los usuarios.
- Luego agrupa o suma por categoría.
