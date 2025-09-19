import numpy as np
import time

# === PARÁMETROS MODIFICABLES ===
num_alumnos = 100  # Cambia a 100, 1000, 10000...
num_materias =  6 # Cambia a 100, 500, 10000...

# === TABLA 1: Alumnos en filas, Materias en columnas ===
matriz1 = np.random.randint(0, 101, size=(num_alumnos, num_materias))

# === TABLA 2: Materias en filas, Alumnos en columnas ===
matriz2 = np.random.randint(0, 101, size=(num_materias, num_alumnos))

# === Mostrar TABLA 1 ===
print("\n=== TABLA 1: Alumnos-Filas x Materias-Columnas ===")
encabezado1 = "       " + " ".join([f"Mat{j+1:>4}" for j in range(num_materias)])
print(encabezado1)
for i, fila in enumerate(matriz1, start=1):
    valores = " ".join([f"{v:>5}" for v in fila])
    print(f"Alum{i:>3} {valores}")

# === Mostrar TABLA 2 ===
print("\n=== TABLA 2: Materias-Filas x Alumnos-Columnas ===")
encabezado2 = "       " + " ".join([f"Alu{j+1:>4}" for j in range(num_alumnos)])
print(encabezado2)
for i, fila in enumerate(matriz2, start=1):
    valores = " ".join([f"{v:>5}" for v in fila])
    print(f"Mat{i:>3} {valores}")

# === FUNCIÓN DE BÚSQUEDA Y TIEMPO ===
def buscar_en_tablas(alumno, materia):
    if not (1 <= alumno <= num_alumnos and 1 <= materia <= num_materias):
        print("\n❌ Índices fuera de rango.")
        return

    # --- Búsqueda en matriz1 ---
    inicio1 = time.time()
    valor1 = matriz1[alumno-1, materia-1]
    fin1 = time.time()

    # --- Búsqueda en matriz2 ---
    inicio2 = time.time()
    valor2 = matriz2[materia-1, alumno-1]
    fin2 = time.time()

    print(f"\n🔎 Alumno {alumno} en Materia {materia}")
    print(f"Valor en Tabla 1: {valor1} (Tiempo: {fin1 - inicio1:.10f} s)")
    print(f"Valor en Tabla 2: {valor2} (Tiempo: {fin2 - inicio2:.10f} s)")

# === EJEMPLO DE BÚSQUEDA ===
buscar_en_tablas(3, 5)




