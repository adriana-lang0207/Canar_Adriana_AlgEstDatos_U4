def ordenamiento_insercion(datos):
    # Ordenamiento por inserción: O(n^2) tiempo y O(1) espacio adicional.
    # Se recorre la lista desde el segundo elemento.
    for i in range(1, len(datos)):
        valor_actual = datos[i]
        j = i - 1
        while j >= 0 and datos[j] > valor_actual: # Mientras existan elementos mayores, se desplazan una posición.
            datos[j + 1] = datos[j]
            j -= 1
        datos[j + 1] = valor_actual# Inserta el elemento en la posición correcta.
    return datos


def merge_sort(datos):
    # Merge Sort: O(n log n) tiempo y O(n) espacio adicional.
    # Si la lista tiene un solo elemento ya está ordenada.
    if len(datos) <= 1:
        return datos.copy()

    mitad = len(datos) // 2
    izquierda = merge_sort(datos[:mitad])
    derecha = merge_sort(datos[mitad:])

    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


def busqueda_lineal(datos, objetivo):
    # Búsqueda lineal: O(n) tiempo y O(1) espacio.
    for indice, valor in enumerate(datos):
        if valor == objetivo:
            return indice
    return -1


def busqueda_binaria(datos_ordenados, objetivo):
    # Búsqueda binaria: O(log n) tiempo y O(1) espacio.
    izquierda = 0
    derecha = len(datos_ordenados) - 1

    while izquierda <= derecha: # Mientras exista un intervalo de búsqueda válido.
        medio = (izquierda + derecha) // 2

        if datos_ordenados[medio] == objetivo:
            return medio
        if datos_ordenados[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return -1
