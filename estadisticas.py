def pais_mayor_poblacion(paises):
    if len(paises) == 0:
        return None
    mayor = paises[0]
    for pais in paises:
        if pais["poblacion"] > mayor["poblacion"]:
            mayor = pais
    return mayor


def pais_menor_poblacion(paises):
    if len(paises) == 0:
        return None
    menor = paises[0]
    for pais in paises:
        if pais["poblacion"] < menor["poblacion"]:
            menor = pais
    return menor


def promedio_poblacion(paises):
    if len(paises) == 0:
        return 0
    suma = 0
    for pais in paises:
        suma += pais["poblacion"]
    return suma / len(paises)


def promedio_superficie(paises):
    if len(paises) == 0:
        return 0
    suma = 0
    for pais in paises:
        suma += pais["superficie"]
    return suma / len(paises)


def cantidad_por_continente(paises):
    conteo = {}
    for pais in paises:
        continente = pais["continente"]
        if continente in conteo:
            conteo[continente] += 1
        else:
            conteo[continente] = 1
    return conteo
