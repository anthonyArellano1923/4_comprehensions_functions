TICKET-101: Conversor de Precios Global (Map + Lambda)
======================================================

Contexto:
"ShopifyClone" se expande a Europa. Todos nuestros precios están en USD y necesitamos convertirlos a EUR para el frontend.

Misión:
Transformar una lista de precios en USD a EUR usando programación funcional.

Requerimientos:
1. Tasa de cambio: 1 USD = 0.85 EUR.
2. Usar `map()` y una `lambda` function. PROHIBIDO usar loops `for` tradicionales.
3. Leer los precios desde `precios_usd.csv`.
4. Guardar los nuevos precios en `precios_eur.txt`.

Input (precios_usd.csv):
item,precio_usd
Camiseta,20
Jean,50
Zapatillas,80
Gorra,15

Output Esperado (precios_eur.txt):
Camiseta: 17.0 EUR
Jean: 42.5 EUR
...

Pistas:
- `map(funcion, lista)` devuelve un iterador.
- Puedes leer el CSV a una lista de diccionarios, y luego mapear solo el campo precio.
