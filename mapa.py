import pygame


class Obstaculo:
    """Una pared del laberinto (ocupa una casilla)."""

    def __init__(self, x, y):
        self.x = x
        self.y = y


class Laberinto:
    """Cuadrícula del juego: guarda las paredes y sabe si una casilla es transitable."""

    COLOR_PARED = (37, 99, 235)
    COLOR_FONDO = (10, 10, 30)

    # Mitad superior del mapa (filas 0-8). La inferior se genera en espejo.
    # '#' pared · '.' moneda · 'o' pistola · ' ' vacío
    _MITAD = [
        "#####################",
        "#o........#........o#",
        "#.###.###.#.###.###.#",
        "#...................#",
        "#.###.#.#####.#.###.#",
        "#.....#...#...#.....#",
        "#####.###.#.###.#####",
        "#.........#.........#",
        "#.###.###...###.###.#",
    ]

    def __init__(self, ancho=21, alto=17):
        self.ancho = ancho
        self.alto = alto
        self.obstaculos = []
        self._ocupadas = set()
        self.monedas_pos = []
        self.pistolas_pos = []
        self.ladron_inicio = (10, 13)
        self.policias_inicio = [(9, 8), (10, 8), (11, 8)]
        self._cargar()

    def _cargar(self):
        filas = self._MITAD + [f for f in reversed(self._MITAD[:-1])]
        assert len(filas) == self.alto and all(len(f) == self.ancho for f in filas)
        for y, fila in enumerate(filas):
            for x, c in enumerate(fila):
                if c == "#":
                    self.añadirObstaculo(x, y)
                elif c == ".":
                    self.monedas_pos.append((x, y))
                elif c == "o":
                    self.pistolas_pos.append((x, y))
        # Las casillas de salida no llevan moneda
        salidas = {self.ladron_inicio, *self.policias_inicio}
        self.monedas_pos = [p for p in self.monedas_pos if p not in salidas]

    # ---- API del UML ----
    def añadirObstaculo(self, x, y):
        if not self.hayObstaculo(x, y):
            self.obstaculos.append(Obstaculo(x, y))
            self._ocupadas.add((x, y))

    def eliminarObstaculo(self, x, y):
        self.obstaculos = [o for o in self.obstaculos if (o.x, o.y) != (x, y)]
        self._ocupadas.discard((x, y))

    def hayObstaculo(self, x, y):
        return (x, y) in self._ocupadas

    def esPosicionValida(self, x, y):
        return 0 <= x < self.ancho and 0 <= y < self.alto and not self.hayObstaculo(x, y)

    def mostrarMapa(self, ventana, tam_celda, offset_y):
        for o in self.obstaculos:
            rect = pygame.Rect(o.x * tam_celda + 1, o.y * tam_celda + offset_y + 1,
                               tam_celda - 2, tam_celda - 2)
            pygame.draw.rect(ventana, self.COLOR_PARED, rect, border_radius=6)
