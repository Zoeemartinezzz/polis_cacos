class Personaje:
    def __init__(self, nombre, posicionX, posicionY, velocidad):
        self.nombre = nombre
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.velocidad = velocidad  # Casillas por segundo

    def mover(self, dx, dy, laberinto):
        nueva_x = self.posicionX + dx
        nueva_y = self.posicionY + dy
        if laberinto.esPosicionValida(nueva_x, nueva_y):
            self.cambiarPosicion(nueva_x, nueva_y)
            return True
        return False

    def cambiarPosicion(self, x, y):
        self.posicionX = x
        self.posicionY = y
        