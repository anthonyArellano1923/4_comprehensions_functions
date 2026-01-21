TICKET-002: Alerta de Stock Bajo
================================

Contexto:
El gerente de almacén necesita un reporte rápido de qué productos tienen menos de 10 unidades en stock para hacer re-stock urgente.

Misión:
Escribir un script que lea la lista de productos y genere una nueva lista solo con los que necesitan reabastecimiento.

Requerimientos:
1. Usar LIST COMPREHENSIONS (Obligatorio). No usar loops 'for' clásicos para la lógica de filtrado final.
2. Leer el archivo `productos.csv`.
3. Generar un archivo `alerta_stock.txt` que diga "PEDIR [Producto] - Stock actual: [Cantidad]".

Input (productos.csv):
id,nombre,stock
1,Teclado Mecanico,5
2,Monitor 24,15
3,Cable HDMI,8
4,Mousepad,50
5,Silla Ergonómica,2

Output Esperado (alerta_stock.txt):
PEDIR Teclado Mecanico - Stock actual: 5
PEDIR Cable HDMI - Stock actual: 8
PEDIR Silla Ergonómica - Stock actual: 2

Pistas:
- Recuerda convertir el stock a int() antes de comparar.
- Tu list comprehension puede iterar sobre la lista de dicts o tuplas que leíste.
