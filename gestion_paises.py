# imports
from validaciones import pedir_texto, pedir_entero_positivo


def existe_pais(paises, nombre):
    for pais in paises:
        if pais["nombre"].lower() == nombre.lower():
            return True
    return False


def agregar_pais(paises):
    print("\n--- Agregar nuevo pais ---")
    nombre = pedir_texto("Nombre del pais: ")

    if existe_pais(paises, nombre):
        print(f"Error: ya existe un pais registrado con el nombre '{nombre}'.")
        return

    poblacion = pedir_entero_positivo("Poblacion: ")
    superficie = pedir_entero_positivo("Superficie en km cuadrado: ")
    continente = pedir_texto("Continente: ")

    nuevo_pais = {
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    }
    paises.append(nuevo_pais)
    print(f"País '{nombre}' agregado correctamente.")


def buscar_pais_por_nombre(paises, nombre):
    resultado = []
    texto_buscado = nombre.lower()
    for pais in paises:
        if texto_buscado in pais["nombre"].lower():
            resultado.append(pais)
    return resultado


def actualizar_pais(paises):
    print("\n--- Actualizar pais ---")
    nombre = pedir_texto("Nombre del pais a actualizar: ")
    encontrados = buscar_pais_por_nombre(paises, nombre)

    if len(encontrados) == 0:
        print("No se encontro ningun pais con ese nombre.")
        return

    if len(encontrados) > 1:
        print("Se encontro mas de un pais con ese texto. Ingrese el nombre exacto:")
        for pais in encontrados:
            print(f" - {pais['nombre']}")
        return

    pais = encontrados[0]
    print(f"Pais encontrado: {pais['nombre']} "
          f"(Poblacion actual: {pais['poblacion']}, Superficie actual: {pais['superficie']})")

    nueva_poblacion = pedir_entero_positivo("Nueva poblacion: ")
    nueva_superficie = pedir_entero_positivo("Nueva superficie en km cuadrado: ")

    pais["poblacion"] = nueva_poblacion
    pais["superficie"] = nueva_superficie
    print("Datos actualizados correctamente.")
