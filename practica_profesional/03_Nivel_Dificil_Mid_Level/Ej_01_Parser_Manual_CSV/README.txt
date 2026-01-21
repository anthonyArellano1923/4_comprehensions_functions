TICKET-201: Parser de CSV Manual (Sin librería)
===============================================

Contexto:
Estamos en un entorno embebido limitado y NO podemos importar la librería `csv`.
Necesitamos leer un archivo separado por comas y convertirlo a una lista de diccionarios manualmente.

Misión:
Escribir una funcion `leer_csv_manual(ruta)` que parsee el archivo.

Requerimientos:
1. Usar `open()` y métodos de strings (`split`, `strip`).
2. La primera línea del archivo SIEMPRE son los headers (claves del dict).
3. Las líneas siguientes son los valores.
4. Manejar el caso de que una línea esté vacía (saltarla).

Input (datos.raw):
id,nombre,edad,ciudad
1,Juan,25,Madrid
2,Ana,30,Barcelona
3,Luis,22,Valencia
,,

Output Esperado:
[
  {'id': '1', 'nombre': 'Juan', 'edad': '25', 'ciudad': 'Madrid'},
  {'id': '2', 'nombre': 'Ana', 'edad': '30', 'ciudad': 'Barcelona'},
  ...
]

Pistas:
- `headers = lineas[0].split(',')`
- `zip(headers, valores)` es muy útil para crear diccionarios.
