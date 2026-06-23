# imports
import csv

def cargar_paises(nombre_archivo):

    paises = []

    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                try:
                    pais = {
                        "nombre": fila["nombre"].strip(),
                        "poblacion": int(fila["poblacion"]),
                        "superficie": int(fila["superficie"]),
                        "continente": fila["continente"].strip()
                    }
                    paises.append(pais)
                except (ValueError, KeyError):
                    print(f"Aviso: se descarto una fila con datos invalidos: {fila}")
    except FileNotFoundError:
        print(f"Aviso: no se encontro el archivo '{nombre_archivo}'. Se iniciara con una lista vacia.")
    except Exception as error:
        print(f"Error inesperado al leer el archivo: {error}")
    return paises


def guardar_paises(paises, nombre_archivo):

    try:
        with open(nombre_archivo, "w", encoding="utf-8", newline="") as archivo:
            campos = ["nombre", "poblacion", "superficie", "continente"]
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for pais in paises:
                escritor.writerow(pais)
        print(f"Datos guardados correctamente en '{nombre_archivo}'.")
    except Exception as error:
        print(f"Error al guardar el archivo: {error}")
