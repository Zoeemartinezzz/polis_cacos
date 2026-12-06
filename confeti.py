import math
import random
import pygame


class Particula:
    """Un trocito de confeti que cae, se balancea y gira."""

    COLORES = [(255, 105, 180), (255, 182, 213), (250, 204, 21), (167, 139, 250),
               (255, 255, 255), (94, 234, 212), (251, 146, 60)]

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.reiniciar(inicial=True)

    def reiniciar(self, inicial=False):
        self.x = random.uniform(0, self.ancho)
        self.y = random.uniform(-self.alto * 0.5, self.alto * 0.3) if inicial else random.uniform(-30, -5)
        self.vy = random.uniform(90, 220)
        self.vx = random.uniform(-30, 30)
        self.tam = random.randint(6, 12)
        self.color = random.choice(self.COLORES)
        self.fase = random.uniform(0, math.tau)
        self.giro = random.uniform(3, 8)

    def actualizar(self, dt):
        self.fase += self.giro * dt
        self.y += self.vy * dt
        self.x += (self.vx + math.sin(self.fase) * 25) * dt
        if self.y > self.alto + 10:
            self.reiniciar()

    def dibujar(self, ventana):
        # El ancho varía con el giro para simular que el papel da vueltas
        ancho = max(2, int(self.tam * abs(math.cos(self.fase))))
        pygame.draw.rect(ventana, self.color, (int(self.x), int(self.y), ancho, self.tam))


class LluviaConfeti:
    """Conjunto de partículas de confeti para la pantalla de victoria."""

    def __init__(self, ancho, alto, cantidad=140):
        self.particulas = [Particula(ancho, alto) for _ in range(cantidad)]

    def actualizar(self, dt):
        for p in self.particulas:
            p.actualizar(dt)

    def dibujar(self, ventana):
        for p in self.particulas:
            p.dibujar(ventana)
