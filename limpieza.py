import csv
import logging
import os

# Configuración del Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def ejecutar_limpieza():
    ruta_raw = "data/raw/ventas_diarias.csv"
    ruta_clean = "data/clean/ventas_limpias.csv"

    logging.info("--- Iniciando proceso de Limpieza de Datos ---")

    try:
        if not os.path.exists(ruta_raw):
            logging.error(f"No se encontraron datos crudos en: {ruta_raw}")
            return

        datos_limpios = []

        # 1. Leer los datos crudos
        with open(ruta_raw, 'r', encoding='utf-8') as archivo_in:
            lector = csv.reader(archivo_in)
            encabezados = next(lector) # Guardamos los títulos
            datos_limpios.append(encabezados)

            # 2. Aplicar reglas de limpieza fila por fila
            for fila in lector:
                # La columna 'Producto' es la posición 2 (0:ID, 1:Fecha, 2:Producto)
                # Transformamos el texto del producto a MAYÚSCULAS
                fila[2] = fila[2].upper()
                datos_limpios.append(fila)
        
        # 3. Guardar los datos limpios en la nueva carpeta
        with open(ruta_clean, 'w', newline='', encoding='utf-8') as archivo_out:
            escritor = csv.writer(archivo_out)
            escritor.writerows(datos_limpios)

        logging.info("Limpieza exitosa. Datos guardados en la zona Clean.")

    except Exception as e:
        logging.error(f"Error durante la limpieza: {e}")

if __name__ == "__main__":
    ejecutar_limpieza()