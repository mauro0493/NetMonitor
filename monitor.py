"""Funciones principales del monitor de servidores y procesamiento de datos.

Este módulo maneja la lectura del archivo de hosts, la ejecución de ping, 
la visualización en consola (usando rich) y la exportación a CSV.
"""

# ----------------------------------------------------------------------
# 1. Importaciones.
# ----------------------------------------------------------------------
import csv
import pathlib # Módulo estándar para manejar rutas de archivos.

# Importaciones de módulos externos
from pythonping import ping 
from rich.table import Table
from rich.console import Console
from rich.progress import track


# ----------------------------------------------------------------------
# 2. Funciones
# ----------------------------------------------------------------------

def cargar_servidores(nombre_archivo: str) -> list[str]:
    """
    Carga una lista de hosts o IPs desde un archivo de texto.

    La función usa pathlib para manejo de rutas y maneja la excepción 
    si el archivo no existe.

    Args:
        nombre_archivo (str): Nombre del archivo de texto (ejemplo: 'servers.txt').

    Returns:
        list[str]: Lista de strings, cada uno siendo un host o IP. 
                   Retorna una lista vacía si el archivo no se encuentra.
    """
    try:
        ruta_archivo = pathlib.Path(nombre_archivo)
        # Leer el archivo con contexto
        with ruta_archivo.open("r", encoding="utf-8") as f: 
            hosts = [line.strip() for line in f if line.strip()]
            return hosts
    except FileNotFoundError:
        return []


def probar_servidores(servidores: list[str], timeout: int = 2000) -> list[dict]:
    """
    Realiza una prueba de ping a cada servidor y mide la latencia.

    Utiliza el módulo 'pythonping' y 'rich.progress.track' para mostrar 
    una barra de progreso durante la ejecución.

    Args:
        servidores (list[str]): Lista de hosts/IPs a probar.
        timeout (int): Timeout máximo en milisegundos (ms). Por defecto 2000ms.

    Returns:
        list[dict]: Lista de diccionarios, cada uno con 'servidor', 
                    'estado' (UP/DOWN/ERROR) y 'latencia_ms'.
    """
    resultados = []
    ping_timeout_s = timeout / 1000 # pythonping espera timeout en segundos

    # Muestra barra de progreso
    for servidor in track(servidores, description="[bold magenta]Monitoreando Hosts...[/bold magenta]"):
        try:
            # Ejecuta ping (1 paquete)
            resultado_ping = ping(servidor, count=1, timeout=ping_timeout_s)
            
            # Chequear estado y latencia
            if resultado_ping.success():
                estado = "UP"
                # Extrae el tiempo de respuesta promedio y lo redondea a 2 decimales
                latencia = round(resultado_ping.rtt_avg_ms, 2)
            else:
                estado = "DOWN"
                latencia = "N/A"

        except Exception:
            # Captura errores fatales de red o DNS que no son fallas de ping
            estado = "ERROR"
            latencia = "N/A"
            
        resultados.append({
            "servidor": servidor, 
            "estado": estado, 
            "latencia_ms": latencia
        })
        
    return resultados


def mostrar_tabla(resultados: list[dict]):
    """
    Muestra los resultados del monitoreo en una tabla formateada por 'rich'.

    Utiliza colores y formatos para hacer la salida más legible.

    Args:
        resultados (list[dict]): Lista de resultados del monitoreo.
    """
    consola = Console()
    tabla = Table(title="[bold blue]Reporte de Disponibilidad de Servidores[/bold blue]", 
                  show_lines=True)
    
    # Definición de Columnas
    tabla.add_column("Servidor", style="bold cyan", justify="left")
    tabla.add_column("Estado", justify="center")
    tabla.add_column("Latencia (ms)", justify="right", style="yellow")

    for resultado in resultados:
        estado = resultado["estado"]
        latencia = str(resultado["latencia_ms"])

        # Aplicación de estilos condicionales
        if estado == "UP":
            estilo = "bold green"
        elif estado == "DOWN":
            estilo = "bold red"
        else:
            estilo = "bold white on red" # los errores son destacados

        # Añadir fila
        tabla.add_row(
            resultado["servidor"],
            f"[{estilo}]{estado}[/{estilo}]",
            latencia
        )

    consola.print(tabla)


def guardar_reporte_csv(resultados: list[dict], ruta_csv: str):
    """
    Guarda el reporte de monitoreo (incluyendo latencia) en un archivo CSV.

    Args:
        resultados (list[dict]): Resultados del monitoreo.
        ruta_csv (str): Ruta y nombre del archivo CSV de salida (ejemplo, 'reporte.csv').
    """
    # Usar el import de csv que está al inicio del archivo
    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f) 
        
        # Encabezados
        writer.writerow(["Servidor", "Estado", "Latencia (ms)"])
        
        # Escritura de datos
        for resultado in resultados:
            writer.writerow([
                resultado["servidor"], 
                resultado["estado"], 
                resultado["latencia_ms"]
            ])