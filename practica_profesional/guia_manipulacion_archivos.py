"""
GUÍA DE MANIPULACIÓN DE ARCHIVOS EN PYTHON
==========================================

Esta guía te servirá de referencia para los ejercicios que requieren lectura
y escritura de datos.

1. APERTURA BÁSICA (Context Manager)
------------------------------------
Siempre usa `with open(...)`. Esto asegura que el archivo se cierre automáticamente
incluso si ocurre un error, evitando corrupción de datos.

Modos comunes:
- 'r': Read (Solo lectura). Error si no existe.
- 'w': Write (Escritura). Sobrescribe si existe, crea si no.
- 'a': Append (Agregar al final). Crea si no existe.
- 'r+': Leer y escribir.

"""

import csv
import os

# Definimos una ruta segura para los ejemplos
base_path = "ejemplo_archivos"
if not os.path.exists(base_path):
    os.makedirs(base_path)


# ---------------------------------------------------------
# 1. LECTURA Y ESCRITURA DE TEXTO PLANO (.txt)
# ---------------------------------------------------------

texto_path = f"{base_path}/notas.txt"

# Escritura
datos_a_escribir = ["Línea 1: Importante", "Línea 2: Revisar logs", "Línea 3: Backup"]
print(f"--- Escribiendo en {texto_path} ---")

with open(texto_path, 'w', encoding='utf-8') as archivo:
    for linea in datos_a_escribir:
        archivo.write(linea + "\n") # .write() no agrega salto de línea automático

# Lectura (Línea por línea - Eficiente para archivos grandes)
print(f"\n--- Leyendo {texto_path} ---")
with open(texto_path, 'r', encoding='utf-8') as archivo:
    for linea in archivo:
        print(f"Leído: {linea.strip()}") # .strip() quita el salto de línea extra


# ---------------------------------------------------------
# 2. LECTURA Y ESCRITURA DE CSV (Módulo csv)
# ---------------------------------------------------------
# El formato CSV (Comma Separated Values) es estándar en la industria.
# Python ofrece el módulo `csv` para manejarlo fácilmente.

csv_path = f"{base_path}/reporte.csv"

# Datos de ejemplo (Lista de diccionarios - Muy común)
ventas = [
    {'producto': 'Laptop', 'precio': 1200, 'cantidad': 5},
    {'producto': 'Mouse', 'precio': 25, 'cantidad': 50},
    {'producto': 'Monitor', 'precio': 300, 'cantidad': 10}
]

# Escritura CSV (DictWriter - Recomendado cuando tienes diccionarios)
print(f"\n--- Escribiendo CSV en {csv_path} ---")
with open(csv_path, 'w', newline='', encoding='utf-8') as csvfile:
    # Definimos los encabezados (nombres de columnas)
    fieldnames = ['producto', 'precio', 'cantidad']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader() # Escribe la fila de títulos
    writer.writerows(ventas) # Escribe todas las filas de datos

# Lectura CSV (DictReader - Convierte cada fila en un diccionario)
print(f"\n--- Leyendo CSV de {csv_path} ---")
with open(csv_path, 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for fila in reader:
        # csv.DictReader lee todo como strings. Debes convertir tipos numéricos manualmente.
        producto = fila['producto']
        total = float(fila['precio']) * int(fila['cantidad'])
        print(f"Producto: {producto} | Total Venta: ${total}")


# ---------------------------------------------------------
# 3. LECTURA MANUAL (Sin módulo csv (Hard mode))
# ---------------------------------------------------------
# A veces (en ejercicios o formatos raros) te pedirán procesar texto crudo.

print(f"\n--- Lectura Manual (Split) ---")
with open(csv_path, 'r', encoding='utf-8') as archivo:
    # Leer todo el contenido o iterar
    lines = archivo.readlines() 
    headers = lines[0].strip().split(',')
    
    for i, line in enumerate(lines[1:], start=1):
        values = line.strip().split(',')
        print(f"Fila {i}: {list(zip(headers, values))}")

print("\n\n✅ Guía completada. Usa estos patrones en tus ejercicios.")
