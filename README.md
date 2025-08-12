# Migrar Música a Spotify

Este script permite crear automáticamente una playlist de Spotify basada en los archivos de música que tengas en tu computadora.

## ¿Qué hace?

El script toma los archivos de música de una carpeta específica, extrae los nombres de las canciones y artistas, los busca en Spotify y crea una playlist con las canciones encontradas.

## Características

- **Limpieza automática de nombres**: Elimina información extra de los nombres de archivo como "(Oficial)", "[HD]", números de pista, etc.
- **Búsqueda inteligente**: Primero busca con artista y canción específicos, luego hace una búsqueda general si no encuentra resultados
- **Modo interactivo opcional**: Permite elegir manualmente entre múltiples opciones cuando hay varias canciones similares
- **Gestión de playlists**: Busca una playlist existente o crea una nueva automáticamente
- **Procesamiento por lotes**: Agrega canciones en grupos de 100 para cumplir con los límites de la API

## Configuración

Antes de usar el script, necesitas configurar las siguientes variables en el archivo `main.py`:

```python
# Credenciales de la API de Spotify (obtener en https://developer.spotify.com/)
SPOTIPY_CLIENT_ID = 'tu-client-id'
SPOTIPY_CLIENT_SECRET = 'tu-client-secret'

# Ruta de la carpeta con archivos de música
RUTA_CARPETA_MUSICA = r'D:\0001 ROCK'

# Usuario y playlist de Spotify
SPOTIFY_USERNAME = 'tu-usuario-de-spotify'
NOMBRE_PLAYLIST = 'Rock'

# Modo interactivo (True para selección manual, False para automático)
MODO_INTERACTIVO = False
```

## Requisitos

### Instalación de dependencias

```bash
pip install spotipy
```

### Configurar API de Spotify

1. Ve a [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/)
2. Crea una nueva aplicación
3. Obtén el `Client ID` y `Client Secret`
4. Agrega `http://127.0.0.1:8888/callback` como Redirect URI en la configuración de tu app

## Uso

1. Configura las variables en `main.py` con tus credenciales y rutas
2. Ejecuta el script:
   ```bash
   python main.py
   ```
3. La primera vez te pedirá autorizar la aplicación en tu navegador
4. El script procesará los archivos y creará/actualizará la playlist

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

```
Autenticación con Spotify exitosa.
Se encontraron 150 archivos de música.

--- Buscando canciones (Modo Interactivo: Desactivado) ---
[COINCIDENCIA ÚNICA] Para 'Led Zeppelin - Stairway to Heaven': Led Zeppelin - Stairway to Heaven
[AUTO-SELECCIÓN] Para 'Queen - Bohemian Rhapsody': Queen - Bohemian Rhapsody
[FALLO] No se encontró resultado para: 'Canción Desconocida'

Se encontró una playlist existente: 'Rock'
Agregando 148 canciones a la playlist 'Rock'...
¡Listo! Se han procesado las canciones.
Puedes ver la playlist aquí: https://open.spotify.com/playlist/xxxxx
```

## Notas

- El script respeta los límites de la API de Spotify
- Si una canción no se encuentra, se omite y continúa con las demás
- Las canciones se agregan a la playlist existente (no se duplican automáticamente)
- Los nombres de archivo se limpian automáticamente para mejorar las búsquedas
