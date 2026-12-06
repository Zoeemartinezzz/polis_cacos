import os
import pygame

# Para que las rutas "recursos/..." funcionen desde cualquier carpeta
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from juego import Juego


def main():
    pygame.init()
    Juego().bucle()
    pygame.quit()


if __name__ == "__main__":
    main()
