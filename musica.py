import pygame


class GestorMusica:
    """Reproduce la música del juego en canales independientes.

    El fondo y la música de la pistola usan el mismo canal (uno se pausa
    mientras suena el otro). El efecto de perder vida y la música final usan
    otro canal, por lo que pueden sonar por encima de la música de fondo.
    """

    VOLUMEN_FONDO = 0.35
    VOLUMEN_PISTOLA = 0.5
    VOLUMEN_VIDA = 0.8
    VOLUMEN_FINAL = 0.6

    ARCHIVOS = {
        "fondo": "recursos/Musica_Fondo.mp3",
        "pistola": "recursos/Musica_Pistola.mp3",
        "victoria": "recursos/Musica_victoria.mp3",
        "perder": "recursos/Musica_Perder.mp3",
        "vida": "recursos/Musica_perdervida.mp3",
    }

    def __init__(self):
        self.disponible = True
        self.sonidos = {}
        self.canal_fondo = None
        self.canal_pistola = None
        self.canal_efecto = None
        try:
            if pygame.mixer.get_init() is None:
                pygame.mixer.init()
            pygame.mixer.set_num_channels(8)
            self.canal_fondo = pygame.mixer.Channel(0)
            self.canal_pistola = pygame.mixer.Channel(1)
            self.canal_efecto = pygame.mixer.Channel(2)
            for clave, ruta in self.ARCHIVOS.items():
                self.sonidos[clave] = pygame.mixer.Sound(ruta)
            self.sonidos["fondo"].set_volume(self.VOLUMEN_FONDO)
            self.sonidos["pistola"].set_volume(self.VOLUMEN_PISTOLA)
            self.sonidos["vida"].set_volume(self.VOLUMEN_VIDA)
            self.sonidos["victoria"].set_volume(self.VOLUMEN_FINAL)
            self.sonidos["perder"].set_volume(self.VOLUMEN_FINAL)
        except (pygame.error, OSError) as error:
            print(f"Aviso: no se pudo cargar la música ({error}). El juego seguirá sin sonido.")
            self.disponible = False

    def iniciar_fondo(self):
        """Música general en bucle; se reanuda si estaba pausada por la pistola."""
        if not self.disponible:
            return
        self.canal_pistola.stop()
        self.canal_efecto.stop()
        if self.canal_fondo.get_busy():
            self.canal_fondo.unpause()
        else:
            self.canal_fondo.play(self.sonidos["fondo"], loops=-1)

    def reproducir_pistola(self):
        """Cambia a la música de persecución pausando la música de fondo."""
        if not self.disponible:
            return
        if self.canal_fondo.get_busy():
            self.canal_fondo.pause()
        self.canal_efecto.stop()
        self.canal_pistola.stop()
        self.canal_pistola.play(self.sonidos["pistola"])

    def terminar_pistola(self):
        """Detiene la música de pistola y reanuda el fondo donde se quedó."""
        if not self.disponible:
            return
        self.canal_pistola.stop()
        if self.canal_fondo.get_busy():
            self.canal_fondo.unpause()
        else:
            self.canal_fondo.play(self.sonidos["fondo"], loops=-1)

    def perder_vida(self):
        """Efecto corto por encima de la música que esté sonando."""
        if not self.disponible:
            return
        self.canal_efecto.stop()
        self.canal_efecto.play(self.sonidos["vida"])

    def reproducir_final(self, victoria):
        """Para toda la música y reproduce la de victoria o derrota una vez."""
        if not self.disponible:
            return
        self.canal_fondo.stop()
        self.canal_pistola.stop()
        self.canal_efecto.stop()
        clave = "victoria" if victoria else "perder"
        self.canal_efecto.play(self.sonidos[clave])

    def detener(self):
        """Detiene toda la música (al cerrar el juego)."""
        if not self.disponible:
            return
        self.canal_fondo.stop()
        self.canal_pistola.stop()
        self.canal_efecto.stop()
