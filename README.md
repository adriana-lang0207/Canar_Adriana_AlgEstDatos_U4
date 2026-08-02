# Laboratorio de eficiencia

## Cómo ejecutar

Abra una terminal en la carpeta del proyecto y ejecute:

```bash
python main.py
```

En Linux también puede usar:

```bash
python3 main.py
```

## Algoritmos comparados

- Ordenamiento por inserción: O(n²).
- Merge Sort: O(n log n).
- Búsqueda lineal: O(n).
- Búsqueda binaria: O(log n).

El programa genera listas de 1.000, 2.000, 4.000 y 8.000 elementos, mide los tiempos con `time.perf_counter()` y muestra la razón entre mediciones consecutivas.
