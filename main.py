import random
import time

from algoritmos import (
    ordenamiento_insercion,
    merge_sort,
    busqueda_lineal,
    busqueda_binaria,
)

TAMANOS = [1000, 2000, 4000, 8000]
REPETICIONES_BUSQUEDA = 1000


def medir_ordenamiento(funcion, datos):
    """Devuelve el tiempo en segundos que tarda."""
    copia = list(datos) # Se trabaja con una copia para no modificar la lista original.
    inicio = time.perf_counter()
    resultado = funcion(copia)
    tiempo = time.perf_counter() - inicio

    lista_ordenada = resultado if resultado is not None else copia

    return tiempo


def medir_busqueda(funcion, datos, objetivo):
    inicio = time.perf_counter()  # Se mide el tiempo total de varias búsquedas.

    for _ in range(REPETICIONES_BUSQUEDA):
        funcion(datos, objetivo)

 # Se divide para obtener el tiempo promedio de una sola búsqueda.
    return (time.perf_counter() - inicio) / REPETICIONES_BUSQUEDA


def mostrar_tabla(nombre, resultados, microsegundos=False):
    print(f"\n{nombre}")
    print(f"{'n':>8} {'tiempo':>16} {'razón':>10}")

    anterior = None
    for n, tiempo in resultados:
        # La razón compara el tiempo actual con la medición anterior.
        razon = "-" if anterior is None else f"{tiempo / anterior:.2f}"
        if microsegundos:
            texto = f"{tiempo * 1_000_000:.4f} us"
        else:
            texto = f"{tiempo:.6f} s"

        print(f"{n:>8} {texto:>16} {razon:>10}")
        anterior = tiempo


def main():
     #Fija la semilla para generar los mismos datos en cada ejecución.
    random.seed(42)
    # Cada lista guardará pares con el tamaño de entrada y el tiempo medido.
    insercion = []
    merge = []
    lineal = []
    binaria = []

    for n in TAMANOS:
        # Genera una lista aleatoria del tamaño actual.
        datos = [random.randint(1, 10**6) for _ in range(n)]
        datos_ordenados = merge_sort(datos)
        objetivo = -1
# Guarda el tamaño y el tiempo obtenido por cada algoritmo.
        insercion.append((n, medir_ordenamiento(ordenamiento_insercion, datos)))
        merge.append((n, medir_ordenamiento(merge_sort, datos)))
        lineal.append((n, medir_busqueda(busqueda_lineal, datos, objetivo)))
        binaria.append((n, medir_busqueda(busqueda_binaria, datos_ordenados, objetivo)))

    print("\nLABORATORIO DE EFICIENCIA")
    mostrar_tabla("Inserción O(n^2)", insercion)
    mostrar_tabla("Merge Sort O(n log n)", merge)
    mostrar_tabla("Búsqueda lineal O(n)", lineal, True)
    mostrar_tabla("Búsqueda binaria O(log n)", binaria, True)


if __name__ == "__main__":
    main()
