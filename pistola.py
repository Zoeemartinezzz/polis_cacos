import pygame


class Pistola:
    """Power-up (la 'bola grande' del Pac-Man): cambia el rol del ladrón."""

    def __init__(self, posicionX, posicionY, tam_celda=34):
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.recogida = False
        img = pygame.image.load("recursos/pistola.png").convert_alpha()
        self.imagen = pygame.transform.smoothscale(img, (tam_celda - 6, tam_celda - 6))

    def recoger(self):
        self.recogida = True

    def dibujar(self, ventana, tam_celda, offset_y):
        if self.recogida:
            return
        r = self.imagen.get_rect(center=(self.posicionX * tam_celda + tam_celda // 2,
                                         self.posicionY * tam_celda + tam_celda // 2 + offset_y))
        ventana.blit(self.imagen, r)
