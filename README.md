# Net Monitor

## Descripción del Programa y Funcionalidad

Net Monitor es una herramienta simple y práctica. Su objetivo principal es monitorear la disponibilidad y el rendimiento de una lista de servidores (hosts o direcciones IP) mediante la ejecución de comandos **PING**.

La aplicación ofrece una interfaz de menú interactiva para:
1.  Cargar la lista de hosts desde el archivo `servers.txt`.
2.  Ejecutar el monitoreo, reportando el estado (`UP`, `DOWN`, `ERROR`) y la **latencia** (tiempo de respuesta promedio) en milisegundos.
3.  Mostrar los resultados en una tabla clara y formateada en la consola (usando el módulo externo **`rich`**).
4.  Guardar el reporte completo en un archivo `reporte.csv`.

---

## 🛠️ Requisitos del Sistema

Para ejecutar Net Monitor, se necesita tener instalado **Python 3.8 o superior**.

## ⚙️ Instrucciones de Ejecución Local

Es fundamental utilizar un Entorno Virtual (`venv`) para aislar las dependencias del proyecto de las librerías instaladas globalmente en su sistema.

### Paso 1: Creación y Activación del Entorno Virtual (`venv`)

| Sistema Operativo | Comando de Creación | Comando de Activación |
| :--- | :--- | :--- |
| **Linux/macOS** | `python3 -m venv venv` | `source venv/bin/activate` |
| **Windows (CMD)** | `py -m venv venv` | `venv\Scripts\activate.bat` |
| **Windows (PowerShell)** | `py -m venv venv` | `.\venv\Scripts\Activate.ps1` |

> Una vez activado el entorno, el prefijo `(venv)` aparecerá en su terminal, indicando que está trabajando en el entorno aislado.

### Paso 2: Instalación de Dependencias

Todas las librerías externas necesarias (módulos **`pythonping`** y **`rich`**) se encuentran listadas en el archivo `requirements.txt`.

Instalar todas las dependencias con el siguiente comando:

pip install -r requirements.txt