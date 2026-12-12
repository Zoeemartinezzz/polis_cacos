# Polis y Cacos

Juego 2D en Python con pygame inspirado en Pac-Man. Proyecto final de Programación Orientada a Objetos (Grado en Ingeniería Informática, ESIC University, curso 2026/2027).

Eres un ladrón que debe recoger todas las monedas del laberinto sin que lo atrapen los policías. Si coges una pistola, cambian los papeles: durante unos segundos los policías huyen de ti y puedes eliminarlos.

## Requisitos

- Python 3.10 o superior
- pygame 2.5 o superior (se instala con `requirements.txt`)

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
| `recursos/` | — | Imágenes del juego |

## Recursos gráficos

Imágenes en `recursos/` (ladrón, policía, moneda y pistola).


## Uso de inteligencia artificial

Uso de claude para el código y eliminacion de fondo de los recursos

## Autores

- Zoe Martínez 
- Raul Cortés
