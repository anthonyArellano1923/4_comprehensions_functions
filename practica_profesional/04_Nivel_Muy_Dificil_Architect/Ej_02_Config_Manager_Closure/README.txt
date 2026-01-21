TICKET-302: Gestor de Configuración (Closures/Scope)
======================================================

Contexto:
Necesitamos un sistema de configuración seguro.
NO QUEREMOS usar variables globales modificables por cualquiera.
Queremos usar el patrón de CLAUSURA (Closure) para encapsular el estado.

Misión:
Crear una fábrica de configuraciones `config_manager()`.

Requerimientos:
1. `config_manager()` debe devolver 3 funciones: `get_config`, `set_config`, `reset_config`.
2. La variable `_config` (diccionario) debe ser LOCAL a `config_manager`, inaccesible desde fuera directamente.
3. `set_config(key, value)` modifica ese diccionario oculto.
4. `get_config(key)` lee de ese diccionario.
5. Demostrar en `main.py` que no puedes acceder al diccionario directamente.

Pistas:
- Una función dentro de otra función recuerda las variables del scope padre (Closure).
- `def manager(): data={}; def get(): return data ... return get`
