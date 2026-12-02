def corte_numeros(numeros):
    """Ordena una lista pequeña con inserción, usando como corte 10 elementos."""
    for i in range(1, len(numeros)):
        valor = numeros[i]
        j = i - 1
        while j >= 0 and numeros[j] > valor:
            numeros[j + 1] = numeros[j]
            j -= 1
        numeros[j + 1] = valor


def ordenar(numeros, corte=10):
    """Devuelve una lista con los números ordenados de menor a mayor."""
    if len(numeros) <= 1:
        return numeros.copy()

    if len(numeros) <= corte:
        resultado = numeros.copy()
        corte_numeros(resultado)
        return resultado

    medio = len(numeros) // 2
    izquierda = ordenar(numeros[:medio], corte)
    derecha = ordenar(numeros[medio:], corte)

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

numeros = [8, 3, 10, 1, 5, 2, 9, 4, 7, 6]

resultado = ordenar(numeros)

print("Lista original:", numeros)
print("Lista ordenada:", resultado)