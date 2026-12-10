import pygame


class Dinero:
    """Moneda pequeña (las 'bolitas' del Pac-Man). Se recoge al pisarla."""

    def __init__(self, posicionX, posicionY, cantidad=10, tam_celda=34):
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.cantidad = cantidad
        self.recogida = False
        tam = tam_celda // 2 - 2
        img = pygame.image.load("recursos/moneda.webp").convert_alpha()
        self.imagen = pygame.transform.smoothscale(img, (tam, tam))

    def recoger(self):
        self.recogida = True
        return self.cantidad

    def dibujar(self, ventana, tam_celda, offset_y):
        if self.recogida:
            return
        r = self.imagen.get_rect(center=(self.posicionX * tam_celda + tam_celda // 2,
                                         self.posicionY * tam_celda + tam_celda // 2 + offset_y))
        ventana.blit(self.imagen, r)
