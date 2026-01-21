TICKET-304: Arquitectura de Plugins
=====================================

Contexto:
Queremos un procesador de texto que pueda tener "Plugins" agregados dinámicamente sin cambiar el código core.
Ej: Un plugin para convertir a Mayúsculas, otro para Censurar groserías.

Misión:
Crear una clase o estructura `TextProcessor` que permita registrar funciones de transformación.

Requerimientos:
1. `processor = TextProcessor()`
2. `processor.register_plugin("mayusculas", lambda txt: txt.upper())`
3. `processor.register_plugin("grito", lambda txt: txt + "!!!")`
4. `processor.process("hola mundo")` -> Debería aplicar TODOS los plugins registrados en orden.
5. Resultado esperado: "HOLA MUNDO!!!" (si se aplicaron ambos).

Pistas:
- El procesador puede tener una lista interna `self._plugins = []`.
- El método process itera esa lista aplicándole la función al texto acumulado.
