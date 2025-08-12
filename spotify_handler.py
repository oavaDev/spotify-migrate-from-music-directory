import spotipy
from spotipy.oauth2 import SpotifyOAuth
from config import (SPOTIPY_CLIENT_ID, SPOTIPY_CLIENT_SECRET, SPOTIPY_REDIRECT_URI, 
                   SPOTIFY_USERNAME, MODO_INTERACTIVO)


class SpotifyHandler:
    def __init__(self):
        self.sp = None
    
    def autenticar(self):
        """Autentica con Spotify y retorna True si es exitoso"""
        try:
            auth_manager = SpotifyOAuth(
                client_id=SPOTIPY_CLIENT_ID,
                client_secret=SPOTIPY_CLIENT_SECRET,
                redirect_uri=SPOTIPY_REDIRECT_URI,
                scope="playlist-modify-public",
                username=SPOTIFY_USERNAME
            )
            self.sp = spotipy.Spotify(auth_manager=auth_manager)
            print("Autenticación con Spotify exitosa.")
            return True
        except Exception as e:
            print(f"Error en la autenticación: {e}")
            return False
    
    def buscar_canciones(self, canciones):
        """Busca canciones en Spotify y retorna sus URIs"""
        if not self.sp:
            print("Error: No hay conexión con Spotify")
            return []
        
        uris_encontradas = []
        print(f"\n--- Buscando canciones (Modo Interactivo: {'Activado' if MODO_INTERACTIVO else 'Desactivado'}) ---")
        
        for artista, titulo in canciones:
            uri = self._buscar_cancion_individual(artista, titulo)
            if uri:
                uris_encontradas.append(uri)
        
        return uris_encontradas
    
    def _buscar_cancion_individual(self, artista, titulo):
        """Busca una canción individual en Spotify"""
        query_original = f"'{artista} - {titulo}'" if artista else f"'{titulo}'"
        if not titulo:
            return None
        
        items = []
        
        # Búsqueda precisa primero
        if artista:
            try:
                resultados = self.sp.search(q=f"artist:{artista} track:{titulo}", type='track', limit=5)
                items = resultados['tracks']['items']
            except Exception as e:
                print(f"[ERROR] Buscando (precisa) '{query_original}': {e}")
                return None
        
        # Búsqueda general si no se encontró nada
        if not items:
            try:
                query = f"{artista} {titulo}" if artista else titulo
                resultados = self.sp.search(q=query, type='track', limit=5)
                items = resultados['tracks']['items']
            except Exception as e:
                print(f"[ERROR] Buscando (general) '{query_original}': {e}")
                return None
        
        if not items:
            print(f"[FALLO] No se encontró resultado para: {query_original}")
            return None
        
        # Manejo de múltiples opciones
        if MODO_INTERACTIVO and len(items) > 1:
            return self._seleccionar_cancion_interactivo(items, query_original)
        else:
            track_elegido = items[0]
            tipo_log = "Coincidencia única" if len(items) == 1 else "Auto-selección"
            print(f"[{tipo_log.upper()}] Para {query_original}: {track_elegido['artists'][0]['name']} - {track_elegido['name']}")
            return track_elegido['uri']
    
    def _seleccionar_cancion_interactivo(self, items, query_original):
        """Permite seleccionar una canción de forma interactiva"""
        print(f"\n[MÚLTIPLES OPCIONES] Para {query_original}. Elige una:")
        for i, track in enumerate(items):
            nombres_artistas = ", ".join([artist['name'] for artist in track['artists']])
            print(f"  [{i+1}] {track['name']} - {nombres_artistas} (Álbum: {track['album']['name']})")
        print("  [0] Omitir esta canción")
        
        while True:
            try:
                eleccion = int(input("Elige una opción (número): "))
                if 0 <= eleccion <= len(items):
                    break
                else:
                    print(f"Por favor, introduce un número entre 0 y {len(items)}.")
            except ValueError:
                print("Entrada no válida. Por favor, introduce un número.")
        
        if eleccion > 0:
            track_elegido = items[eleccion - 1]
            print(f"[AÑADIDA] Se agregó: {track_elegido['artists'][0]['name']} - {track_elegido['name']}")
            return track_elegido['uri']
        else:
            print(f"[OMITIDA] Se omitió: {query_original}")
            return None
    
    def obtener_o_crear_playlist(self, nombre_playlist):
        """Busca una playlist por nombre, si no existe la crea"""
        if not self.sp:
            print("Error: No hay conexión con Spotify")
            return None
        
        user_id = self.sp.me()['id']
        
        # Buscar playlist existente
        playlists = self.sp.current_user_playlists()
        while playlists:
            for playlist in playlists['items']:
                if playlist['name'] == nombre_playlist:
                    print(f"\nSe encontró una playlist existente: '{nombre_playlist}'")
                    return playlist
            if playlists['next']:
                playlists = self.sp.next(playlists)
            else:
                playlists = None
        
        # Crear nueva playlist
        print(f"\nNo se encontró la playlist '{nombre_playlist}'. Creando una nueva...")
        try:
            nueva_playlist = self.sp.user_playlist_create(
                user=user_id,
                name=nombre_playlist,
                public=True,
                description="Playlist creada desde archivos locales."
            )
            print(f"Se ha creado la playlist '{nombre_playlist}' exitosamente.")
            return nueva_playlist
        except Exception as e:
            print(f"Error al crear la playlist: {e}")
            return None
    
    def agregar_canciones_a_playlist(self, playlist_id, uris):
        """Agrega canciones a una playlist en lotes de 100"""
        if not self.sp:
            print("Error: No hay conexión con Spotify")
            return False
        
        try:
            for i in range(0, len(uris), 100):
                chunk = uris[i:i + 100]
                self.sp.playlist_add_items(playlist_id, chunk)
            return True
        except Exception as e:
            print(f"Error al agregar canciones a la playlist: {e}")
            return False
