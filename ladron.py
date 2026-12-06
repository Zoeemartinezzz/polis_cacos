import pygame
from personaje import Personaje


class Ladron(Personaje):
    def __init__(self, posicionX, posicionY, tam_celda=34):
        super().__init__("Ladrón", posicionX, posicionY, velocidad=5)
        self.monedasRecogidas = 0
        self.puntos = 0
        self.vidas = 3
        self.modoPersecucion = False

        self.dir_actual = (0, 0)
        self.dir_deseada = (0, 0)
        self.t_acumulado = 0.0

        # Cargar y ajustar la imagen del ladrón
        img = pygame.image.load("recursos/ladron.webp").convert_alpha()
        self.imagen = pygame.transform.scale(img, (tam_celda - 4, tam_celda - 4))

    def escapar(self):
        self.modoPersecucion = False

    def perseguir(self):
        self.modoPersecucion = True

    def recogerDinero(self, cantidad=10):
        self.monedasRecogidas += 1
        self.puntos += cantidad

    def recogerPistola(self):
        self.activarPersecucion()

    def perderVida(self):
        self.vidas -= 1

    def activarPersecucion(self):
        self.modoPersecucion = True

    def desactivarPersecucion(self):
        self.modoPersecucion = False

    def estarVivo(self):
        return self.vidas > 0

    def actualizar(self, dt, laberinto):
        self.t_acumulado += dt
        intervalo = 1.0 / self.velocidad
        if self.t_acumulado >= intervalo:
            self.t_acumulado = 0.0
            dx_d, dy_d = self.dir_deseada
            if (dx_d, dy_d) != (0, 0) and laberinto.esPosicionValida(
                self.posicionX + dx_d, self.posicionY + dy_d
            ):
                self.dir_actual = self.dir_deseada

            dx, dy = self.dir_actual
            if (dx, dy) != (0, 0):
                self.mover(dx, dy, laberinto)

    def dibujar(self, ventana, tam_celda, offset_y):
        x = self.posicionX * tam_celda + 2
        y = self.posicionY * tam_celda + 2 + offset_y

        # Halo rojo detrás si lleva la pistola activa
        if self.modoPersecucion:
            cx = self.posicionX * tam_celda + tam_celda // 2
            cy = self.posicionY * tam_celda + tam_celda // 2 + offset_y
            pygame.draw.circle(ventana, (239, 68, 68), (cx, cy), tam_celda // 2, 3)

        ventana.blit(self.imagen, (x, y))