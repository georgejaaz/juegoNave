import pygame
import time
import random

# Inicializar pygame
pygame.init()

# Tamaño de la pantalla
ancho = 600
alto = 400

# Colores
blanco = (255, 255, 255)
negro = (0, 0, 0)
rojo = (255, 0, 0)
verde = (0, 255, 0)
azul = (0, 0, 255)

# Crear la ventana
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Juego Viborita")

# Reloj para controlar la velocidad del juego
reloj = pygame.time.Clock()

# Tamaño de los bloques (segmentos de la serpiente)
tam_bloque = 20
velocidad = 10  # Cambia esto para hacer el juego más rápido o lento

# Fuente
fuente = pygame.font.SysFont(None, 35)

def mensaje_final(msg, color):
    texto = fuente.render(msg, True, color)
    ventana.blit(texto, [ancho // 6, alto // 2])

def juego():
    game_over = False
    game_close = False

    # Posición inicial de la serpiente
    x1 = ancho // 2
    y1 = alto // 2

    # Movimiento inicial
    x1_cambio = 0
    y1_cambio = 0

    cuerpo_serpiente = []
    longitud_serpiente = 1

    # Generar comida en posición aleatoria
    comida_x = round(random.randrange(0, ancho - tam_bloque) / tam_bloque) * tam_bloque
    comida_y = round(random.randrange(0, alto - tam_bloque) / tam_bloque) * tam_bloque

    while not game_over:

        while game_close:
            ventana.fill(negro)
            mensaje_final("Perdiste", rojo)
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if evento.key == pygame.K_c:
                        juego()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                game_over = True
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    x1_cambio = -tam_bloque
                    y1_cambio = 0
                elif evento.key == pygame.K_RIGHT:
                    x1_cambio = tam_bloque
                    y1_cambio = 0
                elif evento.key == pygame.K_UP:
                    y1_cambio = -tam_bloque
                    x1_cambio = 0
                elif evento.key == pygame.K_DOWN:
                    y1_cambio = tam_bloque
                    x1_cambio = 0

        x1 += x1_cambio
        y1 += y1_cambio

        # Detectar colisiones con los bordes
        if x1 >= ancho or x1 < 0 or y1 >= alto or y1 < 0:
            game_close = True

        ventana.fill(negro)
        pygame.draw.rect(ventana, verde, [comida_x, comida_y, tam_bloque, tam_bloque])

        cabeza = [x1, y1]
        cuerpo_serpiente.append(cabeza)

        # Mantener solo la longitud actual
        if len(cuerpo_serpiente) > longitud_serpiente:
            del cuerpo_serpiente[0]

        # Verificar si la serpiente se muerde a sí misma
        for segmento in cuerpo_serpiente[:-1]:
            if segmento == cabeza:
                game_close = True

        # Dibujar la serpiente
        for segmento in cuerpo_serpiente:
            pygame.draw.rect(ventana, azul, [segmento[0], segmento[1], tam_bloque, tam_bloque])

        pygame.display.update()

        # Comer comida
        if x1 == comida_x and y1 == comida_y:
            comida_x = round(random.randrange(0, ancho - tam_bloque) / tam_bloque) * tam_bloque
            comida_y = round(random.randrange(0, alto - tam_bloque) / tam_bloque) * tam_bloque
            longitud_serpiente += 1

        reloj.tick(velocidad)

    pygame.quit()
    quit()

juego()
























