TICKET-202: Motor Anti-Fraude (Filter Chains)
==============================================

Contexto:
"BankSecure" procesa miles de transacciones. Necesitamos detectar las sospechosas.
Una transacción es sospechosa SI:
1. El monto es > 1000.
2. O el tipo es "transferencia_internacional".

Misión:
Filtrar las transacciones sospechosas usando `filter` (o list comprehension compleja).

Requerimientos:
1. Leer `transacciones.csv`.
2. Crear una lista de diccionarios con los datos.
3. Aplicar los filtros para encontrar las alertas.
4. Generar un archivo `alertas.txt` con los IDs de las transacciones sospechosas.

Input (transacciones.csv):
id,monto,tipo,pais
tx1,500,compra,ar
tx2,1200,compra,mx
tx3,100,transferencia_internacional,us
tx4,5000,retiro,br
tx5,10,compra,ar

Output Esperado (alertas.txt):
ALERTA: tx2 (Monto alto)
ALERTA: tx3 (Internacional)
ALERTA: tx4 (Monto alto)

Bonus:
- Hazlo en una sola línea de Python usando filter y lambda.
