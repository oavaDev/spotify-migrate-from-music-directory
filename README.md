# Migrar Música a Spotify

Este script permite crear automáticamente una playlist de Spotify basada en los archivos de música que tengas en tu computadora o desde una lista de texto.

## Estructura del proyecto

```
migrar-musica/
│
├── main.py              # Archivo principal
├── config.py            # Configuración del proyecto
├── file_handler.py      # Manejo de archivos y lectura de canciones
├── spotify_handler.py   # Interfaz con la API de Spotify
├── requirements.txt     # Dependencias del proyecto
├── README.md           # Documentación
│
└── datos/              # Carpeta para archivos de canciones
    └── canciones.txt   # Lista de canciones de ejemplo
```

## ¿Qué hace?

El script toma canciones desde dos fuentes posibles:
1. **Archivos de música** de una carpeta específica en tu computadora
2. **Lista de texto** desde un archivo en la carpeta `datos/`

Extrae los nombres de las canciones y artistas, los busca en Spotify y crea una playlist con las canciones encontradas.

## Fuentes de canciones

### 1. Directorio local (por defecto)
Lee archivos de música de una carpeta y extrae información del nombre del archivo.

### 2. Archivo de texto
Lee una lista de canciones desde `datos/canciones.txt` donde cada línea contiene:
- `Artista - Canción` (formato recomendado)
- `Canción` (solo nombre de la canción)
- Líneas que empiecen con `#` se ignoran (comentarios)

## Características

- **Limpieza automática de nombres**: Elimina información extra de los nombres de archivo como "(Oficial)", "[HD]", números de pista, etc.
- **Búsqueda inteligente**: Primero busca con artista y canción específicos, luego hace una búsqueda general si no encuentra resultados
- **Modo interactivo opcional**: Permite elegir manualmente entre múltiples opciones cuando hay varias canciones similares
- **Gestión de playlists**: Busca una playlist existente o crea una nueva automáticamente
- **Procesamiento por lotes**: Agrega canciones en grupos de 100 para cumplir con los límites de la API

## Configuración

## Configuración

Antes de usar el script, necesitas configurar las variables en el archivo `config.py`:

```python
# Credenciales de la API de Spotify (obtener en https://developer.spotify.com/)
SPOTIPY_CLIENT_ID = 'tu-client-id'
SPOTIPY_CLIENT_SECRET = 'tu-client-secret'

# Ruta de la carpeta con archivos de música (solo si usas directorio)
RUTA_CARPETA_MUSICA = r'D:\0001 ROCK'

# Archivo de texto con lista de canciones (solo si usas archivo)
ARCHIVO_CANCIONES = 'datos/canciones.txt'

# Usuario y playlist de Spotify
SPOTIFY_USERNAME = 'tu-usuario-de-spotify'
NOMBRE_PLAYLIST = 'Rock'

# Fuente de canciones: 'directorio' o 'archivo'
FUENTE_CANCIONES = 'directorio'  # Cambiar a 'archivo' para usar el txt

# Modo interactivo (True para selección manual, False para automático)
MODO_INTERACTIVO = False
```

## Configuración de la fuente de canciones

### Para usar archivos de un directorio:
```python
FUENTE_CANCIONES = 'directorio'
RUTA_CARPETA_MUSICA = r'C:\Mi\Carpeta\De\Musica'
```

### Para usar un archivo de texto:
```python
FUENTE_CANCIONES = 'archivo'
ARCHIVO_CANCIONES = 'datos/canciones.txt'
```

El archivo de texto debe tener este formato:
```
# Comentarios empiezan con #
Led Zeppelin - Stairway to Heaven
Queen - Bohemian Rhapsody
# Otra forma (sin artista)
Bohemian Rhapsody
Pink Floyd - Comfortably Numb
```

## Requisitos

### Instalación de dependencias

```bash
pip install -r requirements.txt
```

### Configurar API de Spotify

1. Ve a [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/)
2. Crea una nueva aplicación
3. Obtén el `Client ID` y `Client Secret`
4. Agrega `http://127.0.0.1:8888/callback` como Redirect URI en la configuración de tu app

## Uso

1. Configura las variables en `config.py` con tus credenciales y rutas
2. Instala las dependencias: `pip install -r requirements.txt`
3. Ejecuta el script:
   ```bash
   python main.py
   ```
4. La primera vez te pedirá autorizar la aplicación en tu navegador
5. El script procesará los archivos y creará/actualizará la playlist

## Formatos de archivo soportados

- MP3 (`.mp3`)
- FLAC (`.flac`)
- M4A (`.m4a`)
- WAV (`.wav`)

## Modo Interactivo

Cuando `MODO_INTERACTIVO = True`, el script te permitirá:
- Ver múltiples opciones cuando encuentra canciones similares
- Elegir manualmente cuál es la correcta
- Omitir canciones si ninguna opción es correcta

## Ejemplo de salida

### Usando directorio:
```
Autenticación con Spotify exitosa.

Fuente de canciones: directorio
Se encontraron 150 archivos de música.

--- Buscando canciones (Modo Interactivo: Desactivado) ---
[COINCIDENCIA ÚNICA] Para 'Led Zeppelin - Stairway to Heaven': Led Zeppelin - Stairway to Heaven
[AUTO-SELECCIÓN] Para 'Queen - Bohemian Rhapsody': Queen - Bohemian Rhapsody
```

### Usando archivo de texto:
```
Autenticación con Spotify exitosa.

Fuente de canciones: archivo
Se cargaron 10 canciones desde datos/canciones.txt

--- Buscando canciones (Modo Interactivo: Desactivado) ---
[COINCIDENCIA ÚNICA] Para 'Led Zeppelin - Stairway to Heaven': Led Zeppelin - Stairway to Heaven
[AUTO-SELECCIÓN] Para 'Queen - Bohemian Rhapsody': Queen - Bohemian Rhapsody
```

```
Se encontró una playlist existente: 'Rock'
Agregando 8 canciones a la playlist 'Rock'...
¡Listo! Se han procesado las canciones.
Puedes ver la playlist aquí: https://open.spotify.com/playlist/xxxxx
```

## Notas

- El script está modularizado para facilitar el mantenimiento y la extensibilidad
- Toda la configuración se encuentra en `config.py`
- El manejo de archivos está separado en `file_handler.py`
- La interfaz con Spotify está encapsulada en `spotify_handler.py`
- El script respeta los límites de la API de Spotify
- Si una canción no se encuentra, se omite y continúa con las demás
- Las canciones se agregan a la playlist existente (no se duplican automáticamente)
- Los nombres de archivo se limpian automáticamente para mejorar las búsquedas

## Módulos

### `config.py`
Contiene toda la configuración del proyecto, incluyendo credenciales, rutas y opciones.

### `file_handler.py`
Maneja la lectura de canciones desde directorios locales o archivos de texto.

### `spotify_handler.py`
Encapsula toda la lógica de interacción con la API de Spotify, incluyendo autenticación, búsqueda y manejo de playlists.

### `main.py`
Punto de entrada principal que coordina todos los módulos.
