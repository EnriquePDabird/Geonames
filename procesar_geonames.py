import pandas as pd
import os

def procesar_geonames(archivos_txt, directorio_salida):
    # Definir los nombres estándar de las columnas de GeoNames
    columnas_geonames = [
        'geonameid', 'name', 'asciiname', 'alternatenames', 
        'latitude', 'longitude', 'feature_class', 'feature_code', 
        'country_code', 'cc2', 'admin1_code', 'admin2_code', 
        'admin3_code', 'admin4_code', 'population', 'elevation', 
        'dem', 'timezone', 'modification_date'
    ]

    # Columnas que nos interesan para el sistema RAG
    columnas_finales = [
        'geonameid', 'name', 'feature_code', 'country_code', 
        'admin1_code', 'admin2_code', 'latitude', 'longitude', 'population'
    ]

    # Crear el directorio de salida si no existe
    if not os.path.exists(directorio_salida):
        os.makedirs(directorio_salida)

    for archivo in archivos_txt:
        print(f"Procesando {archivo}...")
        
        # Leer el archivo TXT (separado por tabulaciones)
        df = pd.read_csv(
            archivo, 
            sep='\t', 
            names=columnas_geonames, 
            dtype=str, # Leer como string para evitar pérdida de ceros a la izquierda
            na_values=''
        )

        # Filtrar solo por niveles administrativos 1 y 2
        # ADM1 = División administrativa primaria (ej. Estado, Provincia)
        # ADM2 = División administrativa secundaria (ej. Municipio, Condado)
        df_filtrado = df[df['feature_code'].isin(['ADM1', 'ADM2'])]

        # Seleccionar solo las columnas relevantes para limpiar el archivo
        df_limpio = df_filtrado[columnas_finales]

        # Rellenar valores nulos con un texto vacío para evitar problemas en el CSV
        df_limpio = df_limpio.fillna('')

        # Generar el nombre del archivo de salida
        nombre_base = os.path.splitext(os.path.basename(archivo))[0]
        archivo_salida = os.path.join(directorio_salida, f"{nombre_base}_admin_limpio.csv")

        # Guardar como CSV
        df_limpio.to_csv(archivo_salida, index=False, encoding='utf-8')
        print(f"  -> Guardado exitosamente: {archivo_salida} con {len(df_limpio)} registros.\n")

# Ejecución del script con tus archivos
archivos_entrada = ['MR.txt', 'GT.txt', 'PE.txt'] # Asegúrate de que los archivos estén en la misma carpeta
carpeta_salida = 'datos_csv_limpios'

procesar_geonames(archivos_entrada, carpeta_salida)