import pygame
from pygame.locals import *
from minimax import mejor_movimiento_gato
from game_logic import Tablero

pygame.init()

# CONFIGURACIÓN
CELL = 64
FILAS, COLUMNAS = 10, 12
FPS = 10

ventana = pygame.display.set_mode((COLUMNAS*CELL, FILAS*CELL))
pygame.display.set_caption("Gato y Ratón")

BLANCO = (255, 255, 255)

# TABLERO
tab = Tablero(FILAS, COLUMNAS)
salida = (0, 0)
gato = salida
raton = (FILAS-1, COLUMNAS-1)
tab.gato = gato
tab.raton = raton
tab.salida = salida

# IMÁGENES
def cargar_img(path, size):
    try:
        img = pygame.image.load(path)
        img = pygame.transform.scale(img, size)
        return img
    except:
        # fallback: superficie blanca
        s = pygame.Surface(size)
        s.fill(BLANCO)
        return s

fondo_img = cargar_img("assets/fondo.png", (COLUMNAS*CELL, FILAS*CELL))
gato_img = cargar_img("assets/gato.png", (CELL, CELL))
raton_img = cargar_img("assets/raton.png", (CELL, CELL))
obstaculo_img = cargar_img("assets/obstaculo.png", (CELL, CELL))
salida_img = cargar_img("assets/salida.png", (CELL, CELL))

jugando = True
turno = 0
clock = pygame.time.Clock()

while jugando:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == QUIT:
            jugando = False

    # MOVIMIENTO DEL RATÓN (jugador)
    mov = None
    keys = pygame.key.get_pressed()
    if keys[K_UP]:
        mov = (raton[0]-1, raton[1])
    elif keys[K_DOWN]:
        mov = (raton[0]+1, raton[1])
    elif keys[K_LEFT]:
        mov = (raton[0], raton[1]-1)
    elif keys[K_RIGHT]:
        mov = (raton[0], raton[1]+1)

    if mov and tab.pos_valida(mov):
        raton = mov
        tab.raton = raton
        turno += 1

        # GANA EL RATÓN
        if raton == salida:
            print(f"¡Ganaste! El ratón llegó a la salida en {turno} turnos")
            jugando = False

        # MOVIMIENTO DEL GATO (IA)
        gato = mejor_movimiento_gato(gato, raton, tab)
        tab.gato = gato

        # GANA EL GATO
        if gato == raton:
            print(f"¡Perdiste! El gato atrapó al ratón en {turno} turnos")
            jugando = False

    # DIBUJADO
    ventana.blit(fondo_img, (0, 0))

    for f in range(FILAS):
        for c in range(COLUMNAS):
            pos = (f, c)
            if tab.tablero[f][c] == "#":
                ventana.blit(obstaculo_img, (c*CELL, f*CELL))
            elif pos == salida:
                ventana.blit(salida_img, (c*CELL, f*CELL))

    ventana.blit(gato_img, (gato[1]*CELL, gato[0]*CELL))
    ventana.blit(raton_img, (raton[1]*CELL, raton[0]*CELL))

    pygame.display.update()

pygame.quit()
