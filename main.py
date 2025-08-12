import os
import re
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# Configuración
SPOTIPY_CLIENT_ID = 'tu-client-id'
SPOTIPY_CLIENT_SECRET = 'tu-client-secret'
SPOTIPY_REDIRECT_URI = 'http://127.0.0.1:8888/callback'

# Ruta de la carpeta con archivos de música
RUTA_CARPETA_MUSICA = r'D:\0001 ROCK'

# Usuario y playlist de Spotify
SPOTIFY_USERNAME = 'tu-usuario-de-spotify'
NOMBRE_PLAYLIST = 'Rock'

# Extensiones de audio válidas
EXTENSIONES_VALIDAS = ('.mp3', '.flac', '.m4a', '.wav')

# Modo interactivo para seleccionar canciones manualmente
MODO_INTERACTIVO = False

def limpiar_nombre_archivo(nombre_archivo):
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

def buscar_canciones_en_spotify(sp, canciones):
    uris_encontradas = []
    print(f"\n--- Buscando canciones (Modo Interactivo: {'Activado' if MODO_INTERACTIVO else 'Desactivado'}) ---")
    for artista, titulo in canciones:
        query_original = f"'{artista} - {titulo}'" if artista else f"'{titulo}'"
        if not titulo: continue
        items = []
        if artista:
            try:
                resultados = sp.search(q=f"artist:{artista} track:{titulo}", type='track', limit=5)
                items = resultados['tracks']['items']
            except Exception as e: print(f"[ERROR] Buscando (precisa) '{query_original}': {e}"); continue
        if not items:
            try:
                resultados = sp.search(q=f"{artista} {titulo}" if artista else titulo, type='track', limit=5)
                items = resultados['tracks']['items']
            except Exception as e: print(f"[ERROR] Buscando (general) '{query_original}': {e}"); continue
        if not items: print(f"[FALLO] No se encontró resultado para: {query_original}"); continue
        if MODO_INTERACTIVO and len(items) > 1:
            print(f"\n[MÚLTIPLES OPCIONES] Para {query_original}. Elige una:")
            for i, track in enumerate(items):
                nombres_artistas = ", ".join([artist['name'] for artist in track['artists']])
                print(f"  [{i+1}] {track['name']} - {nombres_artistas} (Álbum: {track['album']['name']})")
            print("  [0] Omitir esta canción")
            while True:
                try:
                    eleccion = int(input("Elige una opción (número): "))
                    if 0 <= eleccion <= len(items): break
                    else: print(f"Por favor, introduce un número entre 0 y {len(items)}.")
                except ValueError: print("Entrada no válida. Por favor, introduce un número.")
            if eleccion > 0:
                track_elegido = items[eleccion - 1]
                uris_encontradas.append(track_elegido['uri'])
                print(f"[AÑADIDA] Se agregó: {track_elegido['artists'][0]['name']} - {track_elegido['name']}")
            else: print(f"[OMITIDA] Se omitió: {query_original}")
        else:
            track_elegido = items[0]
            uris_encontradas.append(track_elegido['uri'])
            tipo_log = "Coincidencia única" if len(items) == 1 else "Auto-selección"
            print(f"[{tipo_log.upper()}] Para {query_original}: {track_elegido['artists'][0]['name']} - {track_elegido['name']}")
    return uris_encontradas

def obtener_o_crear_playlist(sp, user_id, nombre_playlist):
    # Busca una playlist por nombre, si no existe la crea
    playlists = sp.current_user_playlists()
    while playlists:
        for playlist in playlists['items']:
            if playlist['name'] == nombre_playlist:
                print(f"\nSe encontró una playlist existente: '{nombre_playlist}'")
                return playlist
        if playlists['next']:
            playlists = sp.next(playlists)
        else:
            playlists = None
    print(f"\nNo se encontró la playlist '{nombre_playlist}'. Creando una nueva...")
    try:
        nueva_playlist = sp.user_playlist_create(user=user_id, name=nombre_playlist, public=True, description="Playlist creada desde archivos locales.")
        print(f"Se ha creado la playlist '{nombre_playlist}' exitosamente.")
        return nueva_playlist
    except Exception as e:
        print(f"Error al crear la playlist: {e}")
        return None

def main():
    # Autenticación con Spotify
    try:
        auth_manager = SpotifyOAuth(client_id=SPOTIPY_CLIENT_ID, client_secret=SPOTIPY_CLIENT_SECRET, redirect_uri=SPOTIPY_REDIRECT_URI, scope="playlist-modify-public", username=SPOTIFY_USERNAME)
        sp = spotipy.Spotify(auth_manager=auth_manager)
        print("Autenticación con Spotify exitosa.")
    except Exception as e: print(f"Error en la autenticación: {e}"); return

    # Leer archivos de música de la carpeta
    if not os.path.isdir(RUTA_CARPETA_MUSICA): print(f"Error: Ruta no válida: {RUTA_CARPETA_MUSICA}"); return
    nombres_archivos = [f for f in os.listdir(RUTA_CARPETA_MUSICA) if f.lower().endswith(EXTENSIONES_VALIDAS)]
    if not nombres_archivos: print(f"No se encontraron archivos de música en: {RUTA_CARPETA_MUSICA}"); return
    print(f"Se encontraron {len(nombres_archivos)} archivos de música.")
    
    # Limpiar nombres de archivos y buscar en Spotify
    canciones_a_buscar = [limpiar_nombre_archivo(nombre) for nombre in nombres_archivos]
    uris_de_spotify = buscar_canciones_en_spotify(sp, canciones_a_buscar)

    if not uris_de_spotify: print("\nNo se seleccionó ninguna canción para agregar. El proceso ha terminado."); return

    # Crear playlist y agregar canciones
    try:
        user_id = sp.me()['id']
        playlist_destino = obtener_o_crear_playlist(sp, user_id, NOMBRE_PLAYLIST)
        if not playlist_destino: return

        print(f"\nAgregando {len(uris_de_spotify)} canciones a la playlist '{NOMBRE_PLAYLIST}'...")
        for i in range(0, len(uris_de_spotify), 100):
            chunk = uris_de_spotify[i:i + 100]
            sp.playlist_add_items(playlist_destino['id'], chunk)
        print(f"\n¡Listo! Se han procesado las canciones.")
        print(f"Puedes ver la playlist aquí: {playlist_destino['external_urls']['spotify']}")
    except Exception as e:
        print(f"Error al agregar canciones a la playlist: {e}")

if __name__ == '__main__':
    main()