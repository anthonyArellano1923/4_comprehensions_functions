TICKET-205: Módulo de Logging Personalizado
=============================================

Contexto:
No queremos usar la librería `logging` standard porque es muy compleja para este micro-script.
Necesitamos nuestro propio módulo `simple_logger.py`.

Requerimientos:
1. Crear un archivo `simple_logger.py`.
2. Debe tener una función `log(msg, level='INFO')`.
3. Debe escribir en un archivo `app.log` con el timestamp actual.
   (Usa `datetime.datetime.now()` importando `datetime`).
4. Crear un script `main.py` que importe tu módulo y lo use:
   `simple_logger.log("Iniciando sistema")`
   `simple_logger.log("Falla crítica", "ERROR")`

Output Esperado en `app.log`:
[2023-10-20 15:30:00] [INFO] Iniciando sistema
[2023-10-20 15:30:05] [ERROR] Falla crítica

Pistas:
- `from datetime import datetime`
- Modo 'a' (append) en `open()`.
