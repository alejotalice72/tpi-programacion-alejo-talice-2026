# imports
from archivo_csv import cargar_paises, guardar_paises
# crud 
from gestion_paises import agregar_pais, actualizar_pais, buscar_pais_por_nombre
# filtros
from filtros import (
    filtrar_por_continente,
    filtrar_por_rango_poblacion,
    filtrar_por_rango_superficie
)
# ordenamiento
from ordenamientos import (
    ordenar_por_nombre,
    ordenar_por_poblacion,
    ordenar_por_superficie
)
# estadisticas
from estadisticas import (
    pais_mayor_poblacion,
    pais_menor_poblacion,
    promedio_poblacion,
    promedio_superficie,
    cantidad_por_continente
)
# validaciones
from validaciones import pedir_texto, pedir_entero_positivo
# PATH
NOMBRE_ARCHIVO = "paises.csv"


def mostrar_pais(pais):
    print(f"- {pais['nombre']} | Poblacion: {pais['poblacion']} | "
          f"Superficie: {pais['superficie']} km cuadrados | Continente: {pais['continente']}")


def mostrar_lista_paises(lista):
    if len(lista) == 0:
        print("No hay paises para mostrar.")
        return
    for pais in lista:
        mostrar_pais(pais)


# --- MENU ---

def menu_buscar(paises):
    nombre = pedir_texto("Ingrese nombre (o parte) a buscar: ")
    encontrados = buscar_pais_por_nombre(paises, nombre)
    print(f"\nSe encontraron {len(encontrados)} resultado(s):")
    mostrar_lista_paises(encontrados)


def menu_filtrar(paises):
    print("\n--- Filtrar paises ---")
    print("1. Por continente")
    print("2. Por rango de poblacion")
    print("3. Por rango de superficie")
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        continente = pedir_texto("Continente: ")
        resultado = filtrar_por_continente(paises, continente)
    elif opcion == "2":
        minimo = pedir_entero_positivo("Poblacion minima: ")
        maximo = pedir_entero_positivo("Poblacion maxima: ")
        resultado = filtrar_por_rango_poblacion(paises, minimo, maximo)
    elif opcion == "3":
        minimo = pedir_entero_positivo("Superficie minima: ")
        maximo = pedir_entero_positivo("Superficie maxima: ")
        resultado = filtrar_por_rango_superficie(paises, minimo, maximo)
    else:
        print("Opcion invalida.")
        return

    print(f"\nSe encontraron {len(resultado)} pais(es):")
    mostrar_lista_paises(resultado)


def menu_ordenar(paises):
    print("\n--- Ordenar paises ---")
    print("1. Por nombre")
    print("2. Por poblacion")
    print("3. Por superficie")
    opcion = input("Seleccione una opcion: ")
    respuesta = input("Orden descendente? (s/n): ").strip().lower()
    descendente = respuesta == "s"

    if opcion == "1":
        resultado = ordenar_por_nombre(paises, descendente)
    elif opcion == "2":
        resultado = ordenar_por_poblacion(paises, descendente)
    elif opcion == "3":
        resultado = ordenar_por_superficie(paises, descendente)
    else:
        print("Opcion invalida.")
        return

    mostrar_lista_paises(resultado)


def menu_estadisticas(paises):
    print("\n--- Estadisticas ---")
    if len(paises) == 0:
        print("No hay datos cargados.")
        return

    mayor = pais_mayor_poblacion(paises)
    menor = pais_menor_poblacion(paises)

    print(f"País con mayor población: {mayor['nombre']} ({mayor['poblacion']})")
    print(f"País con menor población: {menor['nombre']} ({menor['poblacion']})")
    print(f"Promedio de población: {promedio_poblacion(paises):.2f}")
    print(f"Promedio de superficie: {promedio_superficie(paises):.2f} km²")

    print("Cantidad de países por continente:")
    conteo = cantidad_por_continente(paises)
    for continente, cantidad in conteo.items():
        print(f"  - {continente}: {cantidad}")


def mostrar_menu():
    print("\n========== MENU PRINCIPAL ==========")
    print("1. Agregar pais")
    print("2. Actualizar pais (poblacion y superficie)")
    print("3. Buscar pais por nombre")
    print("4. Filtrar paises")
    print("5. Ordenar paises")
    print("6. Mostrar estadisticas")
    print("7. Mostrar todos los paises")
    print("8. Guardar y salir")
    print("=====================================")


def main():
    print("Cargando datos desde el archivo CSV...")
    paises = cargar_paises(NOMBRE_ARCHIVO)
    print(f"Se cargaron {len(paises)} pais(es).")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar_pais(paises)
        elif opcion == "2":
            actualizar_pais(paises)
        elif opcion == "3":
            menu_buscar(paises)
        elif opcion == "4":
            menu_filtrar(paises)
        elif opcion == "5":
            menu_ordenar(paises)
        elif opcion == "6":
            menu_estadisticas(paises)
        elif opcion == "7":
            print("\n--- Todos los paises ---")
            mostrar_lista_paises(paises)
        elif opcion == "8":
            guardar_paises(paises, NOMBRE_ARCHIVO)
            print("Adios...")
            break
        else:
            print("Opcion invalida. Intente nuevamente.")


# Se encarga de que el codigo se ejecute solamente desde el archivo principal
if __name__ == "__main__":
    main()
