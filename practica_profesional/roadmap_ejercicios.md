# Roadmap y Guía de Generación de Ejercicios Profesionales

Este documento resume la metodología, criterios y estándares definidos para la creación de ejercicios de práctica en este proyecto. Servirá como "contrato" y guía para futuras expansiones a medida que avances en tu curso.

## 1. Filosofía de Diseño: "Simulación Laboral"

El objetivo no es resolver problemas abstractos de algoritmia, sino simular **Tickets de Trabajo** reales de diferentes tipos de empresas.

- **Enunciados Significativos:** Cada ejercicio debe plantear un problema de negocio real (Marketing, Finanzas, Logística, etc.).
- **Rol:** El estudiante actúa como un desarrollador (Junior -> Architect) resolviendo necesidades de un "Cliente" o "Manager".
- **Progresión:** Cada nivel debe preparar las habilidades necesarias para sobrevivir al siguiente.

## 2. Estructura de Dificultad (Niveles)

Los ejercicios se dividen en 4 niveles claros, cada uno simulando un entorno diferente:

### Nivel 1: Onboarding (StartUp Alpha)

- **Perfil:** Becario / Trainee.
- **Foco:** Fundamentos, limpieza de datos básica, scripts de un solo archivo.
- **Tecnologías:** Sets, Listas, Strings, Operadores básicos.

### Nivel 2: Junior Dev (ShopifyClone)

- **Perfil:** Desarrollador Junior Backend.
- **Foco:** Lógica de negocio, transformación de datos, programación funcional básica.
- **Tecnologías:** Dict Comprehensions, Map, Filter, Lambdas, Funciones puras.

### Nivel 3: Mid-Level (BankSecure)

- **Perfil:** Desarrollador Semi-Senior.
- **Foco:** Robustez, manejo de archivos reales, pipelines de datos, manejo de errores.
- **Tecnologías:** `*args`, `**kwargs`, Generadores, CSV manual, Módulos, Logging.

### Nivel 4: Architect (GlobalSys)

- **Perfil:** Tech Lead / Arquitecto.
- **Foco:** Estructura de código, escalabilidad, mantenibilidad, optimización.
- **Tecnologías:** Paquetes, Closures, Scope, Refactoring, Algoritmos O(1), Estructuras de datos anidadas.

## 3. Estándares Técnicos y Herramientas

Dado que el estudiante cuenta con herramientas de calidad de código, todos los ejercicios y soluciones futuras deben adherirse a:

- **PEP8:** Estilo de código estricto (nombres de variables, espaciado, imports).
- **Type Hinting (Pylance/Mypy):**
  - Todas las firmas de función deben tener tipos explícitos.
  - Ejemplo: `def calcular_total(precios: list[float]) -> float:`
  - El código no debe generar errores ni advertencias en Mypy (`mypy --strict`).
- **Documentación:** Docstrings explicativos en cada función.

## 4. Instrucciones de Generación (Feedback del Usuario)

Para futuras creaciones de contenido, seguir estas reglas inquebrantables:

1.  **Volumen:** Mínimo **5 ejercicios** por nivel de dificultad.
2.  **Organización de Archivos:**
    - Cada ejercicio tiene su **propia carpeta**.
    - Dentro debe haber un `README.txt` con las instrucciones.
    - Los datos (CSV, TXT, JSON) deben proveerse como archivos separados dentro de esa carpeta, no solo texto en el enunciado.
3.  **Fuentes de Datos:** Proveer siempre archivos dummy (`.csv`, `.json`, `.log`) para que el estudiante practique `open()` y parsing real.
4.  **Guías de Apoyo:** Si se introduce un concepto técnico nuevo (ej. manejo de archivos binarios), generar primero un script de guía (`guia_concepto.py`) documentado.

## 5. Próximos Pasos (Expansión Continua)

El curso sigue en progreso. A medida que se adquieran nuevos conocimientos, se deben solicitar nuevos paquetes de ejercicios siguiendo este roadmap.

**Futuras áreas a integrar:**

- [ ] POO Avanzada (Clases Abstractas, Herencia).
- [ ] Testing (Unittest/Pytest).
- [ ] Manejo de APIs (Requests).
- [ ] Bases de Datos (SQLAlchemy/SQLite).
- [ ] Concurrencia/Asyncio.

---

_Este archivo debe actualizarse si cambian las preferencias de aprendizaje._
