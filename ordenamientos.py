# Ordena la lista segun el campo que se pase
def ordenar_info(paises, clave, descendente=False):

    lista = paises.copy()
    cantidad = len(lista)

    for i in range(cantidad):
        for j in range(0, cantidad - i - 1):
            valor_actual = lista[j][clave]
            valor_siguiente = lista[j + 1][clave]

            if clave == "nombre":
                valor_actual = valor_actual.lower()
                valor_siguiente = valor_siguiente.lower()

            if not descendente:
                debe_intercambiar = valor_actual > valor_siguiente
            else:
                debe_intercambiar = valor_actual < valor_siguiente

            if debe_intercambiar:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista


def ordenar_por_nombre(paises, descendente=False):
    return ordenar_info(paises, "nombre", descendente)


def ordenar_por_poblacion(paises, descendente=False):
    return ordenar_info(paises, "poblacion", descendente)


def ordenar_por_superficie(paises, descendente=False):
    return ordenar_info(paises, "superficie", descendente)
