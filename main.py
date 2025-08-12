from config import NOMBRE_PLAYLIST
from file_handler import obtener_canciones
from spotify_handler import SpotifyHandler


def main():
    # Inicializar handler de Spotify
    spotify = SpotifyHandler()
    
    # Autenticación con Spotify
    if not spotify.autenticar():
        return
    
    # Obtener canciones según la fuente configurada
    canciones_a_buscar = obtener_canciones()
    
    if not canciones_a_buscar:
        print("No se encontraron canciones para procesar.")
        return
    
    # Buscar canciones en Spotify
    uris_de_spotify = spotify.buscar_canciones(canciones_a_buscar)

    if not uris_de_spotify:
        print("\nNo se seleccionó ninguna canción para agregar. El proceso ha terminado.")
        return

    # Crear playlist y agregar canciones
    playlist_destino = spotify.obtener_o_crear_playlist(NOMBRE_PLAYLIST)
    if not playlist_destino:
        return

    print(f"\nAgregando {len(uris_de_spotify)} canciones a la playlist '{NOMBRE_PLAYLIST}'...")
    
    if spotify.agregar_canciones_a_playlist(playlist_destino['id'], uris_de_spotify):
        print(f"\n¡Listo! Se han procesado las canciones.")
        print(f"Puedes ver la playlist aquí: {playlist_destino['external_urls']['spotify']}")
    else:
        print("Hubo un error al agregar las canciones a la playlist.")


if __name__ == '__main__':
    main()