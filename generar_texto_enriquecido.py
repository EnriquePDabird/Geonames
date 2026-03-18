import pandas as pd
import os

def generar_texto_enriquecido(archivos_csv, directorio_salida):
    # Crear el directorio de salida si no existe
    if not os.path.exists(directorio_salida):
        os.makedirs(directorio_salida)

    # Diccionario para que el LLM entienda qué significa ADM1 y ADM2
    traduccion_nivel = {
        'ADM1': 'una división administrativa de primer nivel (como un estado, departamento o provincia)',
        'ADM2': 'una división administrativa de segundo nivel (como un municipio, cantón o condado)'
    }

    for archivo in archivos_csv:
        print(f"Procesando {archivo} para enriquecimiento de texto...")
        df = pd.read_csv(archivo, dtype=str).fillna('')

        textos_enriquecidos = []

        for index, row in df.iterrows():
            nombre = row['name']
            tipo_codigo = row['feature_code']
            tipo_desc = traduccion_nivel.get(tipo_codigo, 'una entidad administrativa')
            pais = row['country_code']
            admin1 = row['admin1_code']
            admin2 = row['admin2_code']
            lat = row['latitude']
            lon = row['longitude']
            pob = row['population']

            # Construcción de la oración en lenguaje natural
            parrafo = f"El lugar llamado {nombre} es {tipo_desc} ubicado en el país con código ISO '{pais}'. "
            
            # Añadir contexto jerárquico si existe
            if admin1:
                parrafo += f"Pertenece a la región principal con código administrativo de primer nivel '{admin1}'. "
            if admin2:
                parrafo += f"Su código administrativo de segundo nivel es '{admin2}'. "
            
            # Añadir datos geográficos y demográficos
            parrafo += f"Geográficamente, se encuentra en las coordenadas de latitud {lat} y longitud {lon}. "
            
            if pob and pob != '0':
                parrafo += f"Cuenta con una población estimada de {pob} habitantes."

            # Guardar el párrafo (limpiando espacios extra)
            textos_enriquecidos.append(parrafo.strip())

        # Generar archivo de texto de salida (.txt)
        nombre_base = os.path.splitext(os.path.basename(archivo))[0]
        archivo_salida = os.path.join(directorio_salida, f"{nombre_base}_enriquecido.txt")

        # Escribir los párrafos en un archivo de texto, separados por un salto de línea
        with open(archivo_salida, 'w', encoding='utf-8') as f:
            for texto in textos_enriquecidos:
                f.write(texto + "\n\n") # Doble salto de línea para separar cada bloque de contexto
                
        print(f"  -> Archivo de texto enriquecido guardado: {archivo_salida}\n")

# Ejecución del script
# Aquí pondrías los nombres de los archivos CSV que se generaron en el paso anterior
archivos_limpios = ['datos_csv_limpios/MR_admin_limpio.csv', 'datos_csv_limpios/GT_admin_limpio.csv', 'datos_csv_limpios/PE_admin_limpio.csv']
carpeta_textos = 'datos_para_rag'

generar_texto_enriquecido(archivos_limpios, carpeta_textos)