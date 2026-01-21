TICKET-004: Buscador de Intereses Comunes (Match)
=================================================

Contexto:
Queremos lanzar una feature de "Amigos sugeridos" basada en intereses comunes.
Tenemos dos usuarios y sus listas de tags (intereses).

Misión:
Encontrar qué intereses tienen en común usando OPERACIONES DE CONJUNTOS (Sets).

Requerimientos:
1. Leer los archivos `usuario1_tags.txt` y `usuario2_tags.txt`.
2. Convertir las listas en sets.
3. Encontrar la INTERSECCIÓN (elementos que están en ambos).
4. Imprimir: "Intereses comunes: {tag1, tag2, ...}"
5. Encontrar intereses que tiene Usuario 1 pero NO Usuario 2 (Diferencia).

Input 1 (usuario1_tags.txt):
futbol
cine
tecnologia
viajes
musica

Input 2 (usuario2_tags.txt):
tecnologia
arte
musica
cocina
futbol

Output Esperado (Consola):
Intereses comunes: {'futbol', 'tecnologia', 'musica'} (El orden puede variar)
Solo Usuario 1: {'cine', 'viajes'}

Pistas:
- `set_a.intersection(set_b)` o `&`
- `set_a.difference(set_b)` o `-`
