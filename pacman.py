import pygame
import sys

# Inicializar Pygame
pygame.init()

# Colores
NEGRO = (0, 0, 0)
AZUL = (0, 0, 255)
AMARILLO = (255, 255, 0)
BLANCO = (255, 255, 255)

# Dimensiones
ANCHO_CELDA = 40
ALTO_CELDA = 40
MARGEN = 2

# Laberinto básico (1 = muro, 0 = camino)
laberinto = [
    [1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,0,1],
    [1,0,1,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,0,1,0,1],
    [1,1,1,1,1,1,1,1,1,1]
]

FILAS = len(laberinto)
COLUMNAS = len(laberinto[0])

# Tamaño de la ventana
ANCHO = COLUMNAS * (ANCHO_CELDA + MARGEN)
ALTO = FILAS * (ALTO_CELDA + MARGEN)

# Crear pantalla
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mini Pac-Man")

# Reloj
reloj = pygame.time.Clock()

# Posición inicial de Pac-Man
pacman_x = 1
pacman_y = 1

# Puntos (pellets)
puntos = []
for y in range(FILAS):
    for x in range(COLUMNAS):
        if laberinto[y][x] == 0:
            puntos.append((x, y))

# Función para dibujar el laberinto
def dibujar_laberinto():
    pantalla.fill(NEGRO)
    for y in range(FILAS):
        for x in range(COLUMNAS):
            color = AZUL if laberinto[y][x] == 1 else NEGRO
            pygame.draw.rect(pantalla, color,
                [(MARGEN + ANCHO_CELDA) * x,
                 (MARGEN + ALTO_CELDA) * y,
                 ANCHO_CELDA, ALTO_CELDA])

# Función para dibujar puntos
def dibujar_puntos():
    for punto in puntos:
        x, y = punto
        pygame.draw.circle(pantalla, BLANCO,
            [(MARGEN + ANCHO_CELDA) * x + ANCHO_CELDA // 2,
             (MARGEN + ALTO_CELDA) * y + ALTO_CELDA // 2], 5)

# Función para dibujar a Pac-Man
def dibujar_pacman(x, y):
    pygame.draw.circle(pantalla, AMARILLO,
        [(MARGEN + ANCHO_CELDA) * x + ANCHO_CELDA // 2,
         (MARGEN + ALTO_CELDA) * y + ALTO_CELDA // 2], ANCHO_CELDA // 2 - 4)

# Loop del juego
jugando = True
while jugando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False
        elif evento.type == pygame.KEYDOWN:
            nueva_x, nueva_y = pacman_x, pacman_y
            if evento.key == pygame.K_LEFT:
                nueva_x -= 1
            elif evento.key == pygame.K_RIGHT:
                nueva_x += 1
            elif evento.key == pygame.K_UP:
                nueva_y -= 1
            elif evento.key == pygame.K_DOWN:
                nueva_y += 1

            # Verificar si es un camino válido
            if laberinto[nueva_y][nueva_x] == 0:
                pacman_x, pacman_y = nueva_x, nueva_y

                # Comer punto si existe
                if (pacman_x, pacman_y) in puntos:
                    puntos.remove((pacman_x, pacman_y))

    # Dibujar todo
    dibujar_laberinto()
    dibujar_puntos()
    dibujar_pacman(pacman_x, pacman_y)

    # Ver si ganó
    if not puntos:
        print("¡Ganaste!")
        jugando = False

    pygame.display.flip()
    reloj.tick(10)

pygame.quit()
sys.exit()


















