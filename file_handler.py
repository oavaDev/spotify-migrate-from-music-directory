import os
import re
from config import EXTENSIONES_VALIDAS, RUTA_CARPETA_MUSICA, ARCHIVO_CANCIONES, FUENTE_CANCIONES


def limpiar_nombre_archivo(nombre_archivo):
    """Limpia el nombre del archivo para extraer artista y título"""
    nombre_limpio = os.path.splitext(nombre_archivo)[0]
    nombre_limpio = re.sub(r'[\(\[].*?[\)\]]', '', nombre_limpio)
    palabras_basura = ['oficial', 'official', 'video', 'audio', 'letra', 'lyric', 'hq', 'hd']
    regex_basura = r'\b(' + '|'.join(palabras_basura) + r')\b'
    nombre_limpio = re.sub(regex_basura, '', nombre_limpio, flags=re.IGNORECASE)
    nombre_limpio = re.sub(r'^\d+[\s.-]*', '', nombre_limpio)
    nombre_limpio = re.sub(r'\s*[-–_]\s*', ' - ', nombre_limpio)
    nombre_limpio = re.sub(r'\s+', ' ', nombre_limpio).strip()
    
    if ' - ' in nombre_limpio:
        partes = nombre_limpio.split(' - ', 1)
        return partes[0].strip(), partes[1].strip()
    else:
        return None, nombre_limpio


def leer_canciones_desde_directorio():
    """Lee canciones desde un directorio local"""
    if not os.path.isdir(RUTA_CARPETA_MUSICA):
        print(f"Error: Ruta no válida: {RUTA_CARPETA_MUSICA}")
        return []
    
    nombres_archivos = [f for f in os.listdir(RUTA_CARPETA_MUSICA) 
                       if f.lower().endswith(EXTENSIONES_VALIDAS)]
    
    if not nombres_archivos:
        print(f"No se encontraron archivos de música en: {RUTA_CARPETA_MUSICA}")
        return []
    
    print(f"Se encontraron {len(nombres_archivos)} archivos de música.")
    return [limpiar_nombre_archivo(nombre) for nombre in nombres_archivos]


def leer_canciones_desde_archivo():
    """Lee canciones desde un archivo de texto, una por línea"""
    canciones = []
    try:
        with open(ARCHIVO_CANCIONES, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea and not linea.startswith('#'):  # Ignorar líneas vacías y comentarios
                    if ' - ' in linea:
                        partes = linea.split(' - ', 1)
                        artista = partes[0].strip()
                        titulo = partes[1].strip()
                        canciones.append((artista, titulo))
                    else:
                        canciones.append((None, linea))
        print(f"Se cargaron {len(canciones)} canciones desde {ARCHIVO_CANCIONES}")
        return canciones
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ARCHIVO_CANCIONES}")
        return []
    except Exception as e:
        print(f"Error leyendo el archivo {ARCHIVO_CANCIONES}: {e}")
        return []


def obtener_canciones():
    """Obtiene la lista de canciones según la fuente configurada"""
    print(f"Fuente de canciones: {FUENTE_CANCIONES}")
    
    if FUENTE_CANCIONES == 'archivo':
        return leer_canciones_desde_archivo()
    else:
        return leer_canciones_desde_directorio()
