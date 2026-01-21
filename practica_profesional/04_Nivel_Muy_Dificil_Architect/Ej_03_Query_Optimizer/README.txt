TICKET-303: Optimizador de Consultas (Big O Notation)
=====================================================

Contexto:
Un script de data science tarda 10 horas en correr.
Están buscando elementos en una LISTA gigante una y otra vez.

Problema Actual:
```python
usuarios = [ ... 1 millón de datos ... ] # Una lista
for busqueda in consultas: 
    if busqueda in usuarios: # O(N) dentro de un loop -> O(N*M) ¡Lento!
        ...
```

Misión:
Optimizar el algoritmo para que sea casi instantáneo.

Requerimientos:
1. Crear un script que genere dos listas gigantes (100k elementos).
2. Implementar la búsqueda "Mala" (usando listas) y medir el tiempo con `time.time()`.
3. Implementar la búsqueda "Optimizada" (convirtiendo la lista a SET o DICT) y medir tiempo.
4. Imprimir la diferencia de tiempos. Debe ser brutal (segundos vs milisegundos).

Pistas:
- Buscar en un SET es O(1). Buscar en LISTA es O(N).
- `set_usuarios = set(lista_usuarios)`
