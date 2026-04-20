import shutil
import logging
import os

# 1. Configuración del Logging (Paso 4: Trazabilidad)
# Esto nos permite registrar qué pasa durante la ejecución
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def ejecutar_ingesta():
    # Definimos las rutas de origen y destino (Paso 1 y 2)
    ruta_origen = "origen/ventas_diarias.csv"
    ruta_destino = "data/raw/ventas_diarias.csv"

    logging.info("--- Iniciando proceso de ingesta de datos ---")

    try:
        # Validación: Comprobar si el archivo de origen existe
        if not os.path.exists(ruta_origen):
            logging.error(f"El archivo origen no fue encontrado en: {ruta_origen}")
            return

        # 2. Proceso de Ingesta: Copiar el archivo al destino (Paso 3)
        shutil.copy(ruta_origen, ruta_destino)
        logging.info("Archivo copiado correctamente a la zona Raw.")

        # 3. Nivel Medio: Contar los registros procesados
        with open(ruta_destino, 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()
            # Restamos 1 para no contar la fila de los encabezados
            cantidad_registros = len(lineas) - 1 

        logging.info(f"Proceso finalizado con éxito. Registros procesados: {cantidad_registros}")

    except Exception as e:
        # Si algo falla (ej. la carpeta destino no existe o no hay permisos)
        logging.error(f"Error crítico durante la ingesta: {e}")

# Punto de entrada del script
if __name__ == "__main__":
    ejecutar_ingesta()