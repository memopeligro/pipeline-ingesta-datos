import csv
import logging
import os
import oracledb

# Configuración de trazabilidad
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def ejecutar_carga():
    ruta_clean = "data/clean/ventas_limpias.csv"

    # --- CREDENCIALES DE ORACLE ---
    # Ajusta la contraseña y el DSN según tu instalación local
    USUARIO = "HR"
    CONTRASENA = "admin"  # Reemplaza con tu contraseña real
    DSN = "localhost:1521/orcl"          # Puede ser XE, ORCL o XEPDB1
    # ------------------------------

    logging.info("--- Iniciando proceso de Carga a Oracle SQL ---")

    try:
        if not os.path.exists(ruta_clean):
            logging.error(f"No se encontró el archivo limpio en: {ruta_clean}")
            return

        # 1. Leer los datos limpios (omitiendo los encabezados)
        datos_a_cargar = []
        with open(ruta_clean, 'r', encoding='utf-8') as archivo_in:
            lector = csv.reader(archivo_in)
            next(lector) # Saltamos la primera fila (los títulos)
            
            for fila in lector:
                # Transformamos los textos numéricos a enteros (int) para evitar errores en BD
                id_venta = fila[0]
                fecha = fila[1]
                producto = fila[2]
                cantidad = int(fila[3])
                total_venta = int(fila[4])
                
                datos_a_cargar.append((id_venta, fecha, producto, cantidad, total_venta))

        # 2. Conectar a Oracle
        logging.info("Conectando a la base de datos Oracle...")
        conexion = oracledb.connect(user=USUARIO, password=CONTRASENA, dsn=DSN)
        cursor = conexion.cursor()

        # 3. Insertar los datos de forma masiva (executemany es más eficiente que un ciclo for)
        sql_insert = "INSERT INTO ventas (id_venta, fecha, producto, cantidad, total_venta) VALUES (:1, :2, :3, :4, :5)"
        cursor.executemany(sql_insert, datos_a_cargar)

        # 4. Confirmar transacción (Commit) para que los datos queden grabados físicamente
        conexion.commit()
        logging.info(f"Carga exitosa. {cursor.rowcount} registros insertados en la tabla 'ventas'.")

        # 5. Cerrar conexiones
        cursor.close()
        conexion.close()

    except oracledb.Error as error_bd:
        logging.error(f"Error de base de datos Oracle: {error_bd}")
    except Exception as e:
        logging.error(f"Error general durante la carga: {e}")

if __name__ == "__main__":
    ejecutar_carga()