# ==================================================
#   TRES EN RAYA
# ==================================================
# El juego esta casi hecho. Faltan 4 cosas.
# Busca la palabra TODO: hay 4 misiones.
# Hazlas en orden y prueba el juego despues de cada una.
#
# Para salir del juego: cierra la ventana o pulsa Q.
# ==================================================

import pygame
import asyncio
import sys

RESOLUCION = (600, 600)
casillas = 3
tam_celda = (RESOLUCION[0] // casillas, RESOLUCION[1] // casillas)

pygame.init()

pantalla = pygame.display.set_mode(RESOLUCION)
pygame.display.set_caption("Tres en raya")
fuente = pygame.font.Font(None, tam_celda[0])
fuente_ganador = pygame.font.Font(None, 100)

pygame.mixer.init()
pop = pygame.mixer.Sound("pop.ogg")

x = fuente.render("x", True, (0, 0, 0))
o = fuente.render("o", True, (0, 0, 0))

# El tablero tiene 3 filas y 3 columnas.
# En cada casilla hay un numero:
#     0 = vacia
#     1 = X
#     2 = O

tablero:list = []
ganador=0
turno:int = 0


def reiniciar():
    global turno
    turno= 1

    global tablero
    tablero = [[0, 0, 0],
               [0, 0, 0],
               [0, 0, 0]]
    global ganador
    ganador = None


def dibujar_casilla(dibujo, fila, columna):
    ancho, alto = dibujo.get_size()
    x0 = columna * tam_celda[0] + tam_celda[0] // 2 - ancho // 2
    y0 = fila * tam_celda[1] + tam_celda[1] // 2 - alto // 2
    pantalla.blit(dibujo, (x0, y0))


def dibujar_tablero(tablero):
    for i in range(1, casillas):
        pygame.draw.line(pantalla, (0, 0, 0), (tam_celda[0] * i, 0), (tam_celda[0] * i, RESOLUCION[1]), 5)
        pygame.draw.line(pantalla, (0, 0, 0), (0, tam_celda[1] * i), (RESOLUCION[0], tam_celda[1] * i), 5)

    for fila in range(casillas):
        for columna in range(casillas):
            elemento = tablero[fila][columna]

            if elemento == 1:
                dibujar_casilla(x, fila, columna)

            elif elemento == 2:
                dibujar_casilla(o, fila, columna)

def cambiar_turno(turno):
    if turno ==1 :
        turno += 1
    elif turno == 2:
        turno -= 1
    return turno


def hueco(tablero):
    for linea in tablero:
        for columna in linea:
            if columna == 0 :
                return True
    return False

def comprobar(tablero):
    # Filas
    for i in range(3):
        if tablero[i][0] != 0 and tablero[i][0] == tablero[i][1] == tablero[i][2]:
            return tablero[i][0]

    # Columnas
    for i in range(3):
        if tablero[0][i] != 0 and tablero[0][i] == tablero[1][i] == tablero[2][i]:
            return tablero[0][i]

    # Diagonal de arriba a la izquierda hasta abajo a la derecha
    if tablero[1][1] != 0 and tablero[0][0] == tablero[1][1] == tablero[2][2]:
        return tablero[1][1]

    if tablero[1][1] != 0 and tablero[0][2] == tablero[1][1] == tablero[2][0]:
           return tablero[1][1]

    return None

async def main():
   global turno
   global ganador
   reiniciar()

   while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT or (evento.type == pygame.KEYDOWN and evento.key == pygame.K_q):
                pygame.quit()
                sys.exit()

            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == pygame.BUTTON_LEFT:
                if ganador:
                    reiniciar()
                else:
                    raton_x, raton_y = pygame.mouse.get_pos()
                    raton_col = raton_x // tam_celda[0]
                    raton_fil = raton_y // tam_celda[1]

                    # si la casilla esta vacia
                    if tablero[raton_fil][raton_col] == 0:
                        if turno == 1 or turno == 2:
                            tablero[raton_fil][raton_col] = turno
                            pop.play()
                        turno = cambiar_turno(turno)
                        ganador = comprobar(tablero)
                        if  not hueco(tablero) :
                            reiniciar()

        pantalla.fill((255, 255, 255))


        dibujar_tablero(tablero)
        if ganador:
            texto = fuente_ganador.render(f"Gana J{ganador}", True, (255, 0, 0))
            ancho, alto = texto.get_size()
            pantalla.blit(texto, (RESOLUCION[0] // 2 - ancho // 2, RESOLUCION[1] // 2 - alto // 2))

        pygame.display.flip()

        await asyncio.sleep(0)

asyncio.run(main())
