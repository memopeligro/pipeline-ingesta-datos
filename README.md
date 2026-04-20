# Pipeline de Datos: Ingesta Automatizada de Ventas

## Descripción del Proyecto
Este proyecto representa la primera etapa de un Pipeline de Datos (Ingesta). Consiste en un script de Python que automatiza la extracción de un archivo estático de ventas diarias desde un sistema de origen simulado, y lo traslada a una zona de almacenamiento seguro para datos crudos (`raw`).

## Origen y Destino de los Datos
* **Archivo de origen:** `ventas_diarias.csv` (Ubicado en la carpeta `/origen/`)
* **Destino:** Carpeta `/data/raw/`

## Características del Script (`ingesta.py`)
El script cumple con los requisitos de un nivel medio/avanzado:
1. Valida la existencia del archivo de origen antes de procesarlo.
2. Copia el archivo automatizadamente usando la librería `shutil`.
3. Cuenta la cantidad de registros procesados.
4. Implementa trazabilidad (`logging`) para registrar la hora de inicio, el éxito del proceso y los registros totales.

## Cómo ejecutarlo
1. Asegúrate de tener Python instalado.
2. Clona este repositorio o descarga los archivos.
3. Abre una terminal en la carpeta principal del proyecto.
4. Ejecuta el siguiente comando:
   `python ingesta.py`
