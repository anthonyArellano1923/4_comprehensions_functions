TICKET-301: Refactorización de Legado (Spaghetti -> Modular)
============================================================

Contexto:
Heredamos un código terrible `spaghetti.py` que hace TODO: cálculos, impresiones, lógica de negocio.
Es imposible de testear o mantener.

Misión:
Refactorizar este script en UN PAQUETE bien estructurado.

Requerimientos:
1. Crear una carpeta/paquete `juego_rpg`.
2. Crear módulos separados:
   - `juego_rpg/personajes.py` (Lógica de clases/structs de personajes)
   - `juego_rpg/combate.py` (Lógica de daño)
   - `juego_rpg/utils.py` (Funciones auxiliares)
3. Crear `main.py` fuera del paquete que importe y orqueste el juego.
4. NUNCA DEBE HABER un `print` dentro de las funciones de lógica (solo retornar valores).

Input (spaghetti.py a refactorizar):
(Ver archivo adjunto)

Pistas:
- `__init__.py` es necesario para que Python trate una carpeta como paquete.
- Separa Responsabilidades (SRP): El combate no debe saber cómo se imprime por pantalla.
