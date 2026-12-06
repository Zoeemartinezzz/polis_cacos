import pygame


class Boton:
    """Botón rectangular clicable con efecto al pasar el ratón por encima."""

    COLOR = (91, 33, 182)
    COLOR_HOVER = (139, 69, 235)
    COLOR_SOMBRA = (49, 16, 102)
    BLANCO = (255, 255, 255)

    def __init__(self, texto, centro, tamano, fuente):
        self.texto = texto
        self.fuente = fuente
        self.rect = pygame.Rect(0, 0, *tamano)
        self.rect.center = centro

    def contiene(self, pos):
        return self.rect.collidepoint(pos)

    def dibujar(self, ventana, pos_raton):
        encima = self.contiene(pos_raton)
        pygame.draw.rect(ventana, self.COLOR_SOMBRA, self.rect.move(0, 5), border_radius=18)
        pygame.draw.rect(ventana, self.COLOR_HOVER if encima else self.COLOR, self.rect, border_radius=18)
        pygame.draw.rect(ventana, self.BLANCO, self.rect, width=2, border_radius=18)
        s = self.fuente.render(self.texto, True, self.BLANCO)
        ventana.blit(s, s.get_rect(center=self.rect.center))
