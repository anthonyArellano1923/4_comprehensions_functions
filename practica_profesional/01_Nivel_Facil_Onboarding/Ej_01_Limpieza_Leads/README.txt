TICKET-001: Limpieza de Base de Datos de Leads
==============================================

Contexto:
El equipo de Marketing de "StartUp Alpha" ha recolectado correos electrónicos de interesados en la última feria tecnológica, pero la entrada de datos fue manual y caótica. Hay duplicados y correos con errores de formato.

Tu misión es crear un script que limpie esta lista para poder enviarla a nuestro proveedor de Email Marketing.

Requerimientos Técnicos:
1. Leer el archivo 'leads_raw.csv' provisto.
2. Usar SETS para eliminar duplicados de manera eficiente.
3. Filtrar correos inválidos (aquellos que no tengan '@' o que terminen en punto).
4. Guardar la lista limpia en un nuevo archivo 'leads_clean.csv'.

Input (leads_raw.csv):
(Se provee en la carpeta)

Output Esperado (leads_clean.csv):
- Solo correos únicos.
- Todo en minúsculas.
- Sin espacios en blanco al inicio o final.

Pistas:
- Recuerda que al leer un CSV, a veces vienen sucios con espacios.
- Un set() automáticamente elimina duplicados.
- Puedes usar strip() y lower() para normalizar strings.
