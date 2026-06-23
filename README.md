## Integrantes
- Alejo Talice

## Requisitos
- Python 3.x
- No se requieren librerías externas (solo el módulo csv de la biblioteca estándar)

## Cómo ejecutar el programa
1. Descargar o clonar este repositorio
2. Abrir una terminal en la carpeta del proyecto
3. Ejecutar:

  python main.py

4. Usar el menú interactivo que aparece en la consola

Al cerrar el programa con la opción 8. Guardar y salir, los cambios realizados (altas y actualizaciones) se guardan en paises.csv

## Estructura de los datos (paises.csv)

nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Japón,125800000,377975,Asia

Cada país se representa internamente como un diccionario:

{"nombre": "Argentina", "poblacion": 45376763, "superficie": 2780400, "continente": "América"}

## Funcionalidades del menú

1. Agregar país: pide nombre, población, superficie y continente. No permite campos vacíos ni nombres duplicados.
2. Actualizar país: busca por nombre y permite modificar población y superficie.
3. Buscar país por nombre: admite coincidencia parcial (por ejemplo, buscar "an" encuentra "Argentina" y "Alemania").
4. Filtrar países: por continente, por rango de población o por rango de superficie.
5. Ordenar países: por nombre, población o superficie, en orden ascendente o descendente (algoritmo de burbuja implementado manualmente).
6. Mostrar estadísticas: país con mayor y menor población, promedio de población, promedio de superficie y cantidad de países por continente.
7. Mostrar todos los países.
8. Guardar y salir: persiste los cambios en el CSV.

## Ejemplo de uso


========== MENÚ PRINCIPAL ==========
1. Agregar país
2. Actualizar país (población y superficie)
3. Buscar país por nombre
4. Filtrar países
5. Ordenar países
6. Mostrar estadísticas
7. Mostrar todos los países
8. Guardar y salir
=====================================
Seleccione una opción: 6

--- Estadísticas ---
País con mayor población: India (1380004385)
País con menor población: Australia (25788217)
Promedio de población: 228990001.80
Promedio de superficie: 3547303.40 km²
Cantidad de países por continente:
  - América: 3
  - Asia: 2
  - Europa: 2
  - África: 2
  - Oceanía: 1
