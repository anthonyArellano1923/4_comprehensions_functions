TICKET-102: Filtro de Personal Activo (Filter)
==============================================

Contexto:
RRHH necesita enviar correos de fin de año, pero solo a empleados que estén marcados como 'Activo' y que pertenezcan al departamento de 'Ingeniería' o 'Ventas'.

Misión:
Filtrar la lista maestra de empleados usando `filter()`.

Requerimientos:
1. Leer `empleados.csv`.
2. Usar `filter()` con una función (lambda o def) que aplique la lógica compleja:
   (Status == Activo) AND (Depto == Ingenieria OR Depto == Ventas)
3. Imprimir en consola la lista resultante de correos electrónicos.

Input (empleados.csv):
id,nombre,email,status,departamento
1,Ana,ana@demo.com,Activo,Ingenieria
2,Luis,luis@demo.com,Inactivo,Ventas
3,Bea,bea@demo.com,Activo,Marketing
4,Carlos,carlos@demo.com,Activo,Ventas
5,Dani,dani@demo.com,Activo,Ingenieria
6,Eva,eva@demo.com,Permiso,Ingenieria

Output Esperado:
['ana@demo.com', 'carlos@demo.com', 'dani@demo.com']

Pistas:
- Recuerda que `filter` espera una función que devuelva True o False.
