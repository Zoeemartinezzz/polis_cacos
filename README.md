# Polis y Cacos

Juego 2D en Python con pygame inspirado en Pac-Man. Proyecto final de Programación Orientada a Objetos (Grado en Ingeniería Informática, ESIC University, curso 2026/2027).

Eres un ladrón que debe recoger todas las monedas del laberinto sin que lo atrapen los policías. Si coges una pistola, cambian los papeles: durante unos segundos los policías huyen de ti y puedes eliminarlos.

## Requisitos

- Python 3.10 o superior (probado con Python 3.13.9)
- pygame 2.5 o superior (probado con pygame 2.6.1; se instala con `requirements.txt`)
- Altavoces o auriculares para la música (opcional: si no hay audio, el juego funciona igual sin sonido)

## Instalación y ejecución

```
git clone https://github.com/Zoeemartinezzz/polis_cacos.git
cd polis_cacos
pip install -r requirements.txt
python main.py
```

Opcional, con entorno virtual:

```
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
python main.py
```

## Controles

| Tecla / acción | Efecto |
|---|---|
| Flechas o WASD | Mover al ladrón |
| Clic en el botón o ENTER | Empezar / jugar de nuevo |
| F11 | Pantalla completa |
| ESC | Salir |

La ventana se puede redimensionar o maximizar y el juego se escala manteniendo la proporción.

## Reglas

- Cada moneda da 10 puntos. Ganas al recoger todas.
- Empiezas con 3 vidas. Si te toca un policía, pierdes una vida y todos vuelven a su posición inicial. Sin vidas, pierdes.
- Las pistolas (en las esquinas) activan el modo persecución durante 8 segundos: los policías huyen y, si los alcanzas, desaparecen (+200 puntos) y reaparecen pasados unos segundos.

## Música y sonido

- Música de fondo en bucle durante la partida.
- Al coger una pistola suena una música de persecución y, al terminar el modo persecución, vuelve la música de fondo.
- Efectos distintos al perder una vida, al ganar y al perder.
- Si no se puede inicializar el audio, el juego muestra un aviso en la consola y continúa sin sonido.

## Estructura del proyecto

| Archivo | Clase | Responsabilidad |
|---|---|---|
| `main.py` | — | Punto de entrada |
| `juego.py` | `Juego` | Ciclo de la partida, estados, colisiones, reglas y dibujo |
| `personaje.py` | `Personaje` | Clase base: posición, velocidad y movimiento |
| `ladron.py` | `Ladron` | Jugador: vidas, monedas, modo persecución |
| `policia.py` | `Policia` | Enemigo: perseguir, huir, morir y reaparecer |
| `mapa.py` | `Laberinto`, `Obstaculo` | Cuadrícula, paredes y validación de posiciones |
| `moneda.py` | `Dinero` | Monedas recogibles |
| `pistola.py` | `Pistola` | Objeto que activa el modo persecución |
| `boton.py` | `Boton` | Botón clicable de las pantallas de inicio y final |
| `confeti.py` | `Particula`, `LluviaConfeti` | Efecto de la pantalla de victoria |
| `musica.py` | `GestorMusica` | Música de fondo, de persecución y efectos de sonido |
| `recursos/` | — | Imágenes y audios del juego |
| `docs/` | — | Diagrama UML (PDF e imagen) |

## Recursos gráficos y sonoros

Todos los recursos están en `recursos/`.

| Recurso | Descripción | Fuente | 
|---|---|---|---|
| `ladron.webp` | Ladrón (mapache) | google | 
| `policia.png` | Policía | google | 
| `moneda.webp` | Moneda | google |
| `pistola.png` | Pistola | google |
| `Musica_Fondo.mp3`, `Musica_Pistola.mp3`, `Musica_perdervida.mp3`, `Musica_victoria.mp3`, `Musica_Perder.mp3` | Música y efectos | google | 

A las imágenes se les eliminó el fondo para que se vean con transparencia.

## Uso de inteligencia artificial

Se ha usado Claude (Anthropic) como apoyo. Las clases `Personaje`, `Ladron` y `Policia` son la base del juego. Claude se utilizó para generar `juego.py`, `main.py`, `mapa.py`, `moneda.py`, `pistola.py`, `boton.py` y `confeti.py` a partir del UML, para ajustar velocidades, pantallas y escalado, para eliminar el fondo de las imágenes  y para guiar el uso de Git y GitHub. Uso de IA en la música (`musica.py` y los audios).

El detalle completo está en la memoria técnica.

## Autores

- Zoe Martínez
- Raul Cortés
