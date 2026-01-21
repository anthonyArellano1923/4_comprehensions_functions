TICKET-203: Generador de Reportes Dinámicos (*args, **kwargs)
=============================================================

Contexto:
El CEO pide reportes pero siempre cambia de opinión sobre qué filtros usar.
"Dame las ventas de ayer", "No, solo las de México", "Mejor las mayores a 500".

Misión:
Crear una función `generar_reporte(datos, *filtros, **opciones)` ultra flexible.

Requerimientos:
1. `datos`: lista de diccionarios.
2. `*filtros`: Un número variable de FUNCIONES que filtran los datos.
   (Ej: puedes pasar una, dos, o cinco funciones de filtrado).
3. `**opciones`: Configuración del reporte (ej: `titulo="Reporte Mensual"`, `formato="csv"`).

Ejercicio:
- Crea funciones de filtro pequeñas: `filtro_mx(row)`, `filtro_alto_valor(row)`.
- Llama a tu generador pasando `datos` y luego tus funciones de filtro.
- Dentro de `generar_reporte`, aplica TODOS los filtros que lleguen secuencialmente.
- Imprime el título tomado de `**kwargs`.

Pistas:
- Itera sobre `filtros` y ve reduciendo la lista de datos.
