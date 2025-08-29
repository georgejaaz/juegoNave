#1 IMPORTAR LAS HERRAMIENTAS QUE USAREMOS
import pygame #Esta libreria es para crear el juego
import random #esta libreria es para que la comidita aparezca de forma ALEATORIA.

from viborita import velocidad

pygame.init() #INICIALIZAMOS PYGAME

#2 PREPARAR EL ESCENARIO DE JUEGO (PANTALLA Y COLORES Y SABORES Y OLORES...)

#Variables tamaño de pantalla
ancho = 600
alto = 400

#Variables de colores.
blanco = (255,255,255)
negro = (0,0,0)
rojo = (255,0,0)
verde = (0,255,0)
azul = (0,0,255)

#Crear nuestra ventana
ventana = pygame.display.set_mode((ancho,alto))
pygame.display.set_caption("Juego Viborita")


#3 DEFNIR LAS REGLAS DEL JUEGO (VARIABLES DE CONTROL)

#Reloks para controlar la velocidad del juego
reloj = pygame.time.Clock()

#Tamaño de los bloques ( el cuerpo de la serpientita)
tam_bloque = 20
velocidad = 10 # Aumenta este valor o disminuyelo si quieres que el juego vaya más rapido o más lento.



















