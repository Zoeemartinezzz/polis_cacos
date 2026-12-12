import pygame
from mapa import Laberinto
from ladron import Ladron
from policia import Policia
from moneda import Dinero
from pistola import Pistola
from boton import Boton
from confeti import LluviaConfeti
from musica import GestorMusica


class Juego:
    TAM = 34
    HUD = 60
    DURACION_PISTOLA = 8.0      # segundos de modo persecución
    PUNTOS_POLICIA = 200

    MENU, JUGANDO, FIN = "menu", "jugando", "fin"
    BLANCO = (255, 255, 255)
    ROJO = (239, 68, 68)
    ROSA = (255, 105, 180)

    def __init__(self):
        self.mapa = Laberinto()
        self.ancho_ventana = self.mapa.ancho * self.TAM
        self.alto_ventana = self.mapa.alto * self.TAM + self.HUD
        self.pantalla_completa = False
        pygame.display.set_mode((self.ancho_ventana, self.alto_ventana), pygame.RESIZABLE)
        # Lienzo de tamaño fijo donde se dibuja todo; luego se escala a la ventana
        self.ventana = pygame.Surface((self.ancho_ventana, self.alto_ventana))
        pygame.display.set_caption("Ladrón vs Policías")
        self.reloj = pygame.time.Clock()
        self.f_grande = pygame.font.SysFont("arial", 44, bold=True)
        self.f_media = pygame.font.SysFont("arial", 24)
        self.f_hud = pygame.font.SysFont("arial", 22, bold=True)
        self.f_enorme = pygame.font.SysFont("arial", 60, bold=True)
        self.f_peq = pygame.font.SysFont("arial", 18)
        self.f_boton = pygame.font.SysFont("arial", 30, bold=True)
        self._escala = 1.0
        self._offset = (0, 0)
        self.fondo_inicio = self._crear_fondo_inicio()
        self._cargar_decoracion()
        cx, cy = self.ancho_ventana // 2, self.alto_ventana // 2
        self.boton_jugar = Boton("JUGAR", (cx, 480), (260, 66), self.f_boton)
        self.boton_reiniciar = Boton("JUGAR DE NUEVO", (cx, cy + 70), (340, 62), self.f_boton)
        self.estado = self.MENU
        self.victoria = False
        self.corriendo = True
        self._preparar_partida()
        self.musica = GestorMusica()
        self.musica.iniciar_fondo()

    # ---------- ciclo de vida ----------
    def _preparar_partida(self):
        m = self.mapa
        self.ladron = Ladron(*m.ladron_inicio, tam_celda=self.TAM)
        nombres = ["Blinky", "Pinky", "Inky", "Clyde"]
        self.policias = [Policia(n, x, y, self.TAM) for n, (x, y) in zip(nombres, m.policias_inicio)]
        self.monedas = [Dinero(x, y, tam_celda=self.TAM) for x, y in m.monedas_pos]
        self.pistolas = [Pistola(x, y, self.TAM) for x, y in m.pistolas_pos]
        self.monedasTotales = len(self.monedas)
        self.juegoTerminado = False
        self.victoria = False
        self.tiempo_persecucion = 0.0
        self.confeti = None

    def iniciar(self):
        self._preparar_partida()
        self.musica.iniciar_fondo()
        self.estado = self.JUGANDO

    def bucle(self):
        while self.corriendo:
            dt = self.reloj.tick(60) / 1000.0
            self._eventos()
            if self.estado == self.JUGANDO:
                self.actualizar(dt)
            elif self.estado == self.FIN and self.confeti is not None:
                self.confeti.actualizar(dt)
            self.dibujar()
            self._presentar()
        self.musica.detener()

    def _presentar(self):
        """Escala el lienzo al tamaño actual de la ventana manteniendo la proporción."""
        pantalla = pygame.display.get_surface()
        pw, ph = pantalla.get_size()
        escala = min(pw / self.ancho_ventana, ph / self.alto_ventana)
        nw, nh = int(self.ancho_ventana * escala), int(self.alto_ventana * escala)
        if nw < 1 or nh < 1:
            return
        pantalla.fill(self.mapa.COLOR_FONDO)
        img = pygame.transform.smoothscale(self.ventana, (nw, nh))
        self._escala = escala
        self._offset = ((pw - nw) // 2, (ph - nh) // 2)
        pantalla.blit(img, self._offset)
        pygame.display.flip()

    def _a_logico(self, pos):
        """Convierte una posición del ratón en la ventana a coordenadas del lienzo."""
        return ((pos[0] - self._offset[0]) / self._escala, (pos[1] - self._offset[1]) / self._escala)

    def _alternar_pantalla_completa(self):
        self.pantalla_completa = not self.pantalla_completa
        if self.pantalla_completa:
            pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            pygame.display.set_mode((self.ancho_ventana, self.alto_ventana), pygame.RESIZABLE)

    # ---------- entrada ----------
    def _eventos(self):
        teclas = {
            pygame.K_UP: (0, -1), pygame.K_w: (0, -1),
            pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1),
            pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0),
            pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0),
        }
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.corriendo = False
            elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                pos = self._a_logico(e.pos)
                if self.estado == self.MENU and self.boton_jugar.contiene(pos):
                    self.iniciar()
                elif self.estado == self.FIN and self.boton_reiniciar.contiene(pos):
                    self.iniciar()
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_F11:
                    self._alternar_pantalla_completa()
                elif e.key == pygame.K_ESCAPE:
                    self.corriendo = False
                elif self.estado in (self.MENU, self.FIN) and e.key in (pygame.K_RETURN, pygame.K_SPACE):
                    self.iniciar()
                elif self.estado == self.JUGANDO and e.key in teclas:
                    self.ladron.dir_deseada = teclas[e.key]

    # ---------- lógica ----------
    def actualizar(self, dt):
        antes_l = (self.ladron.posicionX, self.ladron.posicionY)
        antes_p = [(p.posicionX, p.posicionY) for p in self.policias]

        self.ladron.actualizar(dt, self.mapa)
        for p in self.policias:
            p.actualizar(dt, self.ladron, self.mapa)

        self._recoger_objetos()
        self.comprobarColisiones(antes_l, antes_p)

        if self.ladron.modoPersecucion:
            self.tiempo_persecucion -= dt
            if self.tiempo_persecucion <= 0:
                self.desactivarModoPersecucion()

        for p in self.policias:
            if not p.vivo:
                p.tiempo_muerto -= dt
                if p.tiempo_muerto <= 0:
                    self.reaparecerPolicia(p)

        if self.comprobarVictoria():
            self.terminarJuego(True)
        elif self.comprobarDerrota():
            self.terminarJuego(False)

    def _recoger_objetos(self):
        pos = (self.ladron.posicionX, self.ladron.posicionY)
        for m in self.monedas:
            if not m.recogida and (m.posicionX, m.posicionY) == pos:
                self.ladron.recogerDinero(m.recoger())
        for pi in self.pistolas:
            if not pi.recogida and (pi.posicionX, pi.posicionY) == pos:
                pi.recoger()
                self.ladron.recogerPistola()
                self.activarModoPersecucion()

    def comprobarColisiones(self, antes_l=None, antes_p=None):
        l = self.ladron
        ahora_l = (l.posicionX, l.posicionY)
        for i, p in enumerate(self.policias):
            if not p.vivo:
                continue
            ahora_p = (p.posicionX, p.posicionY)
            misma = ahora_l == ahora_p
            cruzados = (antes_l is not None and antes_l == ahora_p and antes_p[i] == ahora_l)
            if not (misma or cruzados):
                continue
            if p.huyendo:
                p.morir()
                l.puntos += self.PUNTOS_POLICIA
            else:
                l.perderVida()
                self._reiniciar_posiciones()
                if l.estarVivo():
                    self.musica.perder_vida()
                return

    def _reiniciar_posiciones(self):
        self.ladron.cambiarPosicion(*self.mapa.ladron_inicio)
        self.ladron.dir_actual = self.ladron.dir_deseada = (0, 0)
        for p in self.policias:
            if p.vivo:
                p.reaparecer()
                p.huyendo = False
        self.desactivarModoPersecucion()

    def activarModoPersecucion(self):
        self.tiempo_persecucion = self.DURACION_PISTOLA
        self.ladron.activarPersecucion()
        for p in self.policias:
            if p.vivo:
                p.huyendo = True
        self.musica.reproducir_pistola()

    def desactivarModoPersecucion(self):
        self.ladron.desactivarPersecucion()
        for p in self.policias:
            p.huyendo = False
        self.musica.terminar_pistola()

    def reaparecerPolicia(self, policia):
        policia.reaparecer()
        policia.huyendo = self.ladron.modoPersecucion

    def comprobarVictoria(self):
        return all(m.recogida for m in self.monedas)

    def comprobarDerrota(self):
        return not self.ladron.estarVivo()

    def terminarJuego(self, victoria):
        self.juegoTerminado = True
        self.victoria = victoria
        self.estado = self.FIN
        self.musica.reproducir_final(victoria)
        if victoria:
            self.confeti = LluviaConfeti(self.ancho_ventana, self.alto_ventana)

    # ---------- dibujo ----------
    def _crear_fondo_inicio(self):
        """Degradado lila para la pantalla de inicio (distinto del azul oscuro del mapa)."""
        fondo = pygame.Surface((self.ancho_ventana, self.alto_ventana))
        arriba, abajo = (196, 167, 255), (124, 77, 224)
        for y in range(self.alto_ventana):
            t = y / (self.alto_ventana - 1)
            color = tuple(int(a + (b - a) * t) for a, b in zip(arriba, abajo))
            pygame.draw.line(fondo, color, (0, y), (self.ancho_ventana, y))
        return fondo

    def _cargar_decoracion(self):
        def cargar(nombre, tam):
            img = pygame.image.load(f"recursos/{nombre}").convert_alpha()
            return pygame.transform.smoothscale(img, (tam, tam))
        self.deco_ladron = cargar("ladron.webp", 170)
        self.deco_policia = cargar("policia.png", 170)
        self.deco_pistola = cargar("pistola.png", 90)
        self.deco_moneda = cargar("moneda.webp", 40)

    def _raton_logico(self):
        return self._a_logico(pygame.mouse.get_pos())

    def dibujar(self):
        v = self.ventana
        if self.estado == self.MENU:
            self._dibujar_inicio()
            return

        v.fill(self.mapa.COLOR_FONDO)
        self.mapa.mostrarMapa(v, self.TAM, self.HUD)
        for m in self.monedas:
            m.dibujar(v, self.TAM, self.HUD)
        for pi in self.pistolas:
            pi.dibujar(v, self.TAM, self.HUD)
        for p in self.policias:
            p.dibujar(v, self.TAM, self.HUD)
        self.ladron.dibujar(v, self.TAM, self.HUD)
        self._dibujar_hud()

        if self.estado == self.FIN:
            if self.victoria:
                self._dibujar_victoria()
            else:
                self._dibujar_derrota()
            self.boton_reiniciar.dibujar(v, self._raton_logico())
            self._texto_centrado("ENTER para repetir · ESC para salir", self.f_peq, self.BLANCO, 130)

    def _velo(self, color):
        velo = pygame.Surface((self.ancho_ventana, self.alto_ventana), pygame.SRCALPHA)
        velo.fill(color)
        self.ventana.blit(velo, (0, 0))

    def _dibujar_victoria(self):
        self._velo((60, 20, 100, 185))
        if self.confeti is not None:
            self.confeti.dibujar(self.ventana)
        self._texto_sombra("¡HAS GANADO!", self.f_enorme, self.ROSA, -95)
        self._texto_centrado("¡Has escapado con el botín!", self.f_media, self.BLANCO, -40)
        self._texto_centrado(f"Puntos: {self.ladron.puntos}", self.f_media, self.BLANCO, 0)

    def _dibujar_derrota(self):
        self._velo((30, 0, 0, 205))
        self._texto_sombra("¡TE HAN ATRAPADO!", self.f_enorme, self.ROJO, -95)
        self._texto_centrado("Vuelve a intentarlo", self.f_boton, self.ROJO, -40)
        self._texto_centrado(f"Puntos: {self.ladron.puntos}", self.f_media, self.BLANCO, 0)

    def _dibujar_inicio(self):
        v = self.ventana
        cx = self.ancho_ventana // 2
        v.blit(self.fondo_inicio, (0, 0))

        # Título con sombra
        sombra = self.f_grande.render("LADRÓN vs POLICÍAS", True, (60, 20, 120))
        titulo = self.f_grande.render("LADRÓN vs POLICÍAS", True, self.BLANCO)
        v.blit(sombra, sombra.get_rect(center=(cx + 3, 98)))
        v.blit(titulo, titulo.get_rect(center=(cx, 95)))
        self._texto_y("Recoge todas las monedas sin que te atrapen", self.f_media, 165)
        self._texto_y("Con la pistola, ¡los policías huyen de ti!", self.f_media, 198)

        # Decoración: ladrón y policía frente a frente, pistola y monedas en medio
        v.blit(self.deco_ladron, (60, 245))
        v.blit(self.deco_policia, (self.ancho_ventana - 60 - 170, 245))
        v.blit(self.deco_pistola, self.deco_pistola.get_rect(center=(cx, 330)))
        for dx in (-85, 85):
            v.blit(self.deco_moneda, self.deco_moneda.get_rect(center=(cx + dx, 330)))

        self.boton_jugar.dibujar(v, self._raton_logico())
        self._texto_y("Flechas / WASD para moverte · ENTER para jugar", self.f_peq, 568)
        self._texto_y("F11 pantalla completa · ESC para salir", self.f_peq, 594)

    def _dibujar_hud(self):
        v = self.ventana
        l = self.ladron
        v.blit(self.f_hud.render(f"Puntos: {l.puntos}", True, self.BLANCO), (15, 6))
        v.blit(self.f_hud.render(f"Monedas: {l.monedasRecogidas}/{self.monedasTotales}", True, self.BLANCO), (190, 6))
        v.blit(self.f_hud.render(f"Vidas: {max(l.vidas, 0)}", True, self.ROJO), (420, 6))
        if l.modoPersecucion:  # segunda línea: nunca se solapa con las vidas
            txt = self.f_hud.render(f"¡PERSECUCIÓN! {self.tiempo_persecucion:0.1f}s", True, self.ROJO)
            v.blit(txt, (15, 32))

    def _texto_sombra(self, texto, fuente, color, dy):
        cx, cy = self.ancho_ventana // 2, self.alto_ventana // 2 + dy
        sombra = fuente.render(texto, True, (0, 0, 0))
        self.ventana.blit(sombra, sombra.get_rect(center=(cx + 3, cy + 3)))
        s = fuente.render(texto, True, color)
        self.ventana.blit(s, s.get_rect(center=(cx, cy)))

    def _texto_y(self, texto, fuente, y, color=(255, 255, 255)):
        s = fuente.render(texto, True, color)
        self.ventana.blit(s, s.get_rect(center=(self.ancho_ventana // 2, y)))

    def _texto_centrado(self, texto, fuente, color, dy):
        s = fuente.render(texto, True, color)
        self.ventana.blit(s, s.get_rect(center=(self.ancho_ventana // 2, self.alto_ventana // 2 + dy)))
