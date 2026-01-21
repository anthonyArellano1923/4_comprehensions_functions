TICKET-003: Normalizador de Nombres de Usuarios
=============================================

Contexto:
Nuestro formulario de registro permitía escribir nombres de cualquier forma. Tenemos base de datos con nombres como "juan perez", "MARIA LOPEZ", "carlos De la fuente".
Necesitamos mostrarlos bonitos en el perfil del usuario.

Misión:
Crear una función `normalizar_nombre(nombre_sucio)` que devuelva el nombre en formato "Title Case" (Primera letra mayúscula, resto minúscula).

Requerimientos:
1. Definir una función que acepte 1 argumento.
2. Usar métodos de strings de Python.
3. El script debe leer `nombres_raw.txt` y mostrar en consola (print) la lista corregida.

Input (nombres_raw.txt):
juan perez
MARIA LOPEZ
pepe
ANNA SMITH
carlos

Output en Consola:
Juan Perez
Maria Lopez
Pepe
Anna Smith
Carlos

Bonus:
- ¿Qué pasa si "carlos " tiene un espacio al final? Asegúrate de limpiarlo.
