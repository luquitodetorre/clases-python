import pygame
import sys
from math import ceil

pygame.init()
RESOLUCION = (640, 480)
pantalla = pygame.display.set_mode(RESOLUCION, pygame.FULLSCREEN)
reloj = pygame.Clock()

tam_casilla = 16
zoom = 1.0

# definir colores
negro = (0, 0, 0)
blanco = (255, 255, 255)
amarillo = (255, 255, 0)

casillas = []

# crear un "suelo"
for columna in range(0, RESOLUCION[0], tam_casilla):
    casillas.append(pygame.Rect(columna, (RESOLUCION[1] - 5 * tam_casilla), tam_casilla, tam_casilla))


# crear clase jugador
class Jugador:
    def __init__(self, pos):
        self.x, self.y = pos
        self.rect = pygame.Rect(self.x, self.y, tam_casilla, tam_casilla * 2)
        self.color = amarillo
        self.velocidad = 5
        self.vel_x, self.vel_y = 0, 0
        self.cayendo = True

    def actualizar(self):
        # --- Eje X ---
        self.x += self.vel_x
        self.rect.x = self.x
        for casilla in casillas:
            if self.rect.colliderect(casilla):
                if self.vel_x > 0:
                    self.rect.right = casilla.left
                    self.x = self.rect.x
                elif self.vel_x < 0:
                    self.rect.left = casilla.right
                    self.x = self.rect.x



        self.y += self.vel_y
        self.vel_y += 0.16
        self.rect.y = self.y
        self.cayendo = True

        for casilla in casillas:
            if self.rect.colliderect(casilla):
                if self.vel_y > 0:
                    self.rect.bottom = casilla.top
                    self.y = self.rect.y
                    self.vel_y = 0
                    self.cayendo = False
                elif self.vel_y < 0:
                    self.rect.top = casilla.bottom
                    self.y = self.rect.y
                    self.vel_y = 0

    def dibujar(self):
        dibujar_rect(self.rect, self.color)


jugador = Jugador((RESOLUCION[0] // 2, RESOLUCION[1] // 2))


def aplicar_zoom(x: float, y: float) -> tuple[float, float]:
    cam_x = jugador.x + jugador.rect.width / 2
    cam_y = jugador.y + jugador.rect.height / 2

    x_nuevo = (x - cam_x) * zoom + RESOLUCION[0] / 2
    y_nuevo = (y - cam_y) * zoom + RESOLUCION[1] / 2

    return (x_nuevo, y_nuevo)


def desaplicar_zoom(x: float, y: float) -> tuple[float, float]:
    cam_x = jugador.x + jugador.rect.width / 2
    cam_y = jugador.y + jugador.rect.height / 2

    x_nuevo = (x - RESOLUCION[0] / 2) / zoom + cam_x
    y_nuevo = (y - RESOLUCION[1] / 2) / zoom + cam_y

    return (x_nuevo, y_nuevo)


def dibujar_rect(rect: pygame.Rect, color: tuple[int, int, int]):
    x, y = aplicar_zoom(rect.x, rect.y)

    pygame.draw.rect(pantalla, color, (ceil(x), ceil(y), ceil(rect.width * zoom), ceil(rect.height * zoom)))


def dibujar_casillas():
    for i in casillas:
        dibujar_rect(i,(250,50,80))



def casilla_raton() -> tuple[int, int]:
    raton_x, raton_y = pygame.mouse.get_pos()

    x, y = desaplicar_zoom(raton_x, raton_y)

    x -= x % tam_casilla
    y -= y % tam_casilla

    return (int(x), int(y))


def eliminar_casilla(x: int, y: int) -> bool:
    for casilla in casillas:
        if casilla.collidepoint(x, y):
            casillas.remove(casilla)
            return True

    return False


while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT or (evento.type == pygame.KEYDOWN and evento.key == pygame.K_q):
            pygame.quit()
            sys.exit()
        if evento.type == pygame.MOUSEWHEEL:
            zoom = max(0.25, min(4.0, zoom + 0.05 * evento.y))
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == pygame.BUTTON_LEFT:
                x, y = casilla_raton()
                if not any(c.collidepoint(x, y) for c in casillas):
                    casillas.append(pygame.Rect(x, y, tam_casilla, tam_casilla))
            elif evento.button == pygame.BUTTON_RIGHT:
                x, y = casilla_raton()
                eliminar_casilla(x, y)

    keys = pygame.key.get_pressed()

    jugador.vel_x = 0
    if keys[pygame.K_d]:
        jugador.vel_x = jugador.velocidad
    if keys[pygame.K_a]:
        jugador.vel_x = -jugador.velocidad
    if keys[pygame.K_w]:
        jugador.vel_y = -jugador.velocidad


    jugador.actualizar()

    # renderizado
    pantalla.fill(negro)
    dibujar_casillas()
    jugador.dibujar()
    pygame.display.flip()

    reloj.tick(60)
