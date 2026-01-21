TICKET-103: Indexación Rápida de Usuarios (Dict Comprehension)
============================================================

Contexto:
El backend está lento porque buscamos usuarios iterando una lista cada vez.
Necesitamos construir un "Índice" o "Hash Map" para busquedas O(1).

Misión:
Transformar una lista de tuplas (id, nombre, rol) en un diccionario donde la clave (`key`) sea el ID.

Requerimientos:
1. Usar DICT COMPREHENSION.
2. Leer el archivo `usuarios.txt` (formato: id,nombre,rol).
3. El resultado debe ser un diccionario: `{ '55': {'nombre': 'Juan', 'rol': 'Admin'}, ... }`
4. Probar buscar el ID '99' e imprimir sus datos.

Input (usuarios.txt):
55,Juan,Admin
22,Maria,Editor
99,Pedro,Viewer
10,Luisa,Editor

Output Esperado (estructura interna):
{
  '55': {'nombre': 'Juan', 'rol': 'Admin'},
  '22': {'nombre': 'Maria', 'rol': 'Editor'},
  ...
}

Pistas:
- `line.split(',')` te dará las partes.
- `{ id: {...} for id, nom, rol in lista_parseada }`
