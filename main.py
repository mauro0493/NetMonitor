#!/usr/bin/env python3
"""Punto de entrada principal para la aplicación Net Monitor.

Gestiona el flujo de trabajo interactivo, cargando servidores, 
ejecutando pruebas de conectividad y mostrando/guardando los resultados.
"""

from monitor import (
    cargar_servidores,
    probar_servidores,
    mostrar_tabla,
    guardar_reporte_csv,
)


def mostrar_menu():
    """Muestra el menú de opciones disponibles para el usuario."""
    print("\n\n=== Net Monitor - Herramienta de Disponibilidad ===")
    print("1. Cargar servidores desde 'servers.txt'")
    print("2. Probar conectividad (PING con Latencia)")
    print("3. Mostrar tabla de resultados (Usando Rich)")
    print("4. Guardar Reporte CSV")
    print("5. Salir")


def main():
    """Función principal que ejecuta el bucle interactivo del monitor."""
    servidores = []
    resultados = []

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                # El manejo de errores de FileNotFoundError está en monitor.py
                servidores = cargar_servidores("servers.txt")
                if servidores:
                    print(f"{len(servidores)} servidores cargados correctamente.")
                else:
                    print("No se encontraron servidores en 'servers.txt' o el archivo está vacío.")
            except Exception as e:
                print(f"Error al cargar servidores: {e}")

        elif opcion == "2":
            if servidores:
                print("Iniciando pruebas de conectividad...")
                # timeout está en ms
                resultados = probar_servidores(servidores, timeout=2000)
                print("Pruebas completadas.")
            else:
                print("Primero debe cargar los servidores (Opción 1).")

        elif opcion == "3":
            if resultados:
                mostrar_tabla(resultados)
            else:
                print("Primero debe ejecutar las pruebas (Opción 2).")

        elif opcion == "4":
            if resultados:
                guardar_reporte_csv(resultados, "reporte.csv")
                print("Reporte guardado con éxito en 'reporte.csv'.")
            else:
                print("No hay resultados para guardar. Ejecute las pruebas primero (Opción 2).")

        elif opcion == "5":
            print("Saliendo de Net Monitor. Adiós!")
            break

        else:
            print("Opción inválida. Por favor, seleccione un número del 1 al 5.")


if __name__ == "__main__":
    main()