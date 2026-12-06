import os
import random
import pygame
from personaje import Personaje


class Policia(Personaje):
    def __init__(self, nombre, posicionX, posicionY, tam_celda=34):
        super().__init__(nombre, posicionX, posicionY, velocidad=3.5)
        self.spawnX = posicionX
        self.spawnY = posicionY
        self.vivo = True
        self.huyendo = False
        self.tiempo_muerto = 0.0
        self.ultima_dir = (0, 0)
        self.t_acumulado = 0.0

        # Cargar y ajustar la imagen del policía
        img = pygame.image.load("recursos/policia.png").convert_alpha()
        self.imagen = pygame.transform.scale(img, (tam_celda - 4, tam_celda - 4))

        # Opcional: segunda imagen para cuando huye
        if os.path.exists("recursos/policia_huyendo.png"):
            img_h = pygame.image.load("recursos/policia_huyendo.png").convert_alpha()
            self.imagen_huyendo = pygame.transform.scale(img_h, (tam_celda - 4, tam_celda - 4))
        else:
            self.imagen_huyendo = None

    def _movimientos_posibles(self, laberinto):
        direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        validas = []
        for dx, dy in direcciones:
            if laberinto.esPosicionValida(self.posicionX + dx, self.posicionY + dy):
                validas.append((dx, dy))

        opuesta = (-self.ultima_dir[0], -self.ultima_dir[1])
        if len(validas) > 1 and opuesta in validas:
            validas.remove(opuesta)
        return validas

    def perseguir(self, ladron, laberinto):
        validas = self._movimientos_posibles(laberinto)
        if not validas:
            return
        if random.random() < 0.2:
            dx, dy = random.choice(validas)
        else:
            dx, dy = min(
                validas,
                key=lambda d: abs((self.posicionX + d[0]) - ladron.posicionX)
                + abs((self.posicionY + d[1]) - ladron.posicionY),
            )
        self.mover(dx, dy, laberinto)
        self.ultima_dir = (dx, dy)

    def escapar(self, ladron, laberinto):
        validas = self._movimientos_posibles(laberinto)
        if not validas:
            return
        dx, dy = max(
            validas,
            key=lambda d: abs((self.posicionX + d[0]) - ladron.posicionX)
            + abs((self.posicionY + d[1]) - ladron.posicionY),
        )
        self.mover(dx, dy, laberinto)
        self.ultima_dir = (dx, dy)

    def morir(self):
        self.vivo = False
        self.huyendo = False
        self.tiempo_muerto = 4.0

    def reaparecer(self):
        self.vivo = True
        self.huyendo = False
        self.cambiarPosicion(self.spawnX, self.spawnY)
        self.ultima_dir = (0, 0)

    def actualizar(self, dt, ladron, laberinto):
        if not self.vivo:
            return
        vel_actual = self.velocidad * 0.7 if self.huyendo else self.velocidad
        self.t_acumulado += dt
        if self.t_acumulado >= 1.0 / vel_actual:
            self.t_acumulado = 0.0
            if self.huyendo:
                self.escapar(ladron, laberinto)
            else:
                self.perseguir(ladron, laberinto)

    def dibujar(self, ventana, tam_celda, offset_y):
        if not self.vivo:
            return
        x = self.posicionX * tam_celda + 2
        y = self.posicionY * tam_celda + 2 + offset_y

        if self.huyendo and self.imagen_huyendo is not None:
            ventana.blit(self.imagen_huyendo, (x, y))
        else:
            if self.huyendo:
                cx = self.posicionX * tam_celda + tam_celda // 2
                cy = self.posicionY * tam_celda + tam_celda // 2 + offset_y
                pygame.draw.circle(ventana, (100, 220, 255), (cx, cy), tam_celda // 2, 3)
            ventana.blit(self.imagen, (x, y))