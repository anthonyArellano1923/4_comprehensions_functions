TICKET-204: Pipeline de Procesamiento de Logs
=============================================

Contexto:
Tenemos logs de servidor con formato: "TIMESTAMP | LEVEL | MSG".
Necesitamos saber cuántos ERROR hubo.

Input (server.log):
2023-01-01 10:00:00 | INFO | Server started
2023-01-01 10:05:00 | WARN | High latency
2023-01-01 10:10:00 | ERROR | DB Connection failed
2023-01-01 10:11:00 | INFO | Health check
2023-01-01 10:15:00 | ERROR | Timeout

Misión (Pipeline):
Construir una cadena de generadores o funciones.
1. `leer_archivo()` -> yield linea
2. `parsear_log()` -> yield dict {level, msg}
3. `filtrar_errores()` -> yield dict (solo si level == ERROR)
4. `contar()` -> retorna int.

Requerimientos:
- Intentar usar GENERADORES (`yield`) si te sientes cómodo, sino listas.
- El código debe leerse como un pipeline: `contar(filtrar(parsear(leer(archivo))))`.

Output:
Total Errors: 2
