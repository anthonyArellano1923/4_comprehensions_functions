TICKET-104: Totalizador de Ventas Semanales (Reduce)
======================================================

Contexto:
Finanzas necesita saber el total bruto de ventas de la semana pasada.
Tenemos una lista simple de montos flotantes.

Misión:
Sumar todos los valores usando `functools.reduce`. Está prohibido usar `sum()`.

Requerimientos:
1. Importar `reduce` de `functools`.
2. Leer `ventas.txt` (un monto por línea).
3. Usar `reduce` con una lambda para acumular el total.
4. Imprimir: "Total Ventas: $XXXX.XX"

Input (ventas.txt):
120.50
30.00
55.20
1000.00
15.50

Output:
Total Ventas: $1221.20

Pistas:
- `reduce(lambda oscar, item: oscar + item, lista)`
- Recuerda convertir los strings del archivo a float.
