#Importar librerias necesarias.
import pygame
import random #Para generar posiciones aleatorias de los enemigos
import math #Calcular distancia entre objetos.
from pygame import mixer

pygame.init() #Inicializa TODOS los módulos de Pygame.
pantalla = pygame.display.set_mode((800,600))
pygame.display.set_caption('INVASIÓN ESPACIAL')
icono = pygame.image.load('ovni.png') #CARGAS LA IMAGEN
pygame.display.set_icon(icono) #ASIGNAS LA IMAGEN

#---CARGA DE IMÁGENES Y SONIDOS-----
fondo = pygame.image.load('Fondo.jpg')
cohete_espacial = pygame.image.load('cohete-espacial.png')
municion = pygame.image.load('bala.png')

#----CARGA DE MÚSICA DE FONDO----
mixer.music.load('MusicaFondo.mp3')
mixer.music.set_volume(0.1)
mixer.music.play(-1) #MUSICA INDEFINIDAMENTE (-1)

#----VARIABLES DE LOS ENEMIGOS (LISTAS)----
img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 10 #ESTE ES EL NÚMERO DE ENEMIGOS EN PANTALLA

#----VARIABLES DE POSICION INICIAL DEL JUGADOR----
jugador_x = 368 #POSICION INICIAL EN EJE X
jugador_y = 500 #POSICION INICIAL EN EJE Y
jugador_x_cambio = 0 #AL INICIO NO SE MUEVE SOLITO, por eso su cambio es 0.

#----CREAMOS LOOP PARA GENERAR ENEMIGOS UNO POR UNO Y AÑADIRLOS A NUESTRAS LISTAS----
for enemigo in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load('astronave.png'))
    enemigo_x.append(random.randint(0,736)) #POSICIÓN INICIAL X ALEATORIA
    enemigo_y.append(random.randint(70,200))#POSICIÓN INICIAL Y ALEATORIA
    enemigo_x_cambio.append(0.1)#VELOCIDAD MOVIMIENTO HORIZONAL
    enemigo_y_cambio.append(70)#VELOCIDAD MOVIMIENTO VERTICAL PERO AL TOCAR CON EL BORDE

#---VARIABLES DE LA BALA----
bala_x = 0 #este lo voy a cambiar conforme se este moviendo mi jugador.
bala_y = 500 #POSICION INICIAL DE LA BALA ( CERCA DEL JUGADOR)
bala_y_cambio = 1 #VELOCIDAD DE BALA
bala_visible = False #La bala no va a ser visible hasta que la disparen.


#----VARIABLES DE PUNTAJE Y TEXTOS----
puntaje = 0
fuente = pygame.font.Font('1968odyssey.ttf',32)
texto_x = 10
texto_y = 10
fuente_gameover = pygame.font.Font('1968odyssey.ttf',40)
texto_gameover_x = 350
texto_gameover_y = 250

#---FUNCIONES DEL JUEGO----

#--FUNCIÓN PARA QUE NUESTRO JUGADOR SE DIBUJE--
def jugador (x,y):
    pantalla.blit(cohete_espacial, (x,y))

#--FUNCIÓN PARA PINTAR A NUESTROS ENEMIGOS--
def enemigos(x,y, i):
    #Esta función va a dibujar la imagen del enemigo 'i' que tengamos en nuestra lista en las coordenadas(x,y)
    pantalla.blit(img_enemigo[i], (x,y))

#---FUNCIÓN PARA DISPARAR LAS BALAS---
def disparar_bala(x,y):
    global bala_visible
    bala_visible = True
    pantalla.blit(municion, (x+16, y+10))

#---FUNCIÓN PARA CALCULAR COLISIONES---
def hay_colision(x1, y1, x2, y2):
    distancia = math.sqrt(math.pow(x1 - x2, 2) + math.pow(y1 - y2, 2))
    if distancia < 27:
        return True
    else:
        return False

#---FUNCIONES PARA MOSTRAR EL TEXTO---
def mostrar_puntaje(x,y):
    texto = fuente.render(f'Puntaje: {puntaje}', True, (255,255,255), (0,0,0))
    pantalla.blit(texto, (x,y))

def texto_final():
    mi_fuente_gameover = fuente_gameover.render('JUEGO FINALIZADO',True, (255,0,0), (255,255,255))
    pantalla.blit(mi_fuente_gameover, (60, 200))



#-----BUCLE PRINCIPAL DEL JUEGO----
ejecutando = True
while ejecutando:
    #1. PINTAMOS EL FONDO
    pantalla.blit(fondo,(0,0)) #esta linea borra lo del fotograma anterior.

    #2MANEJO DE EVENTOS
    for evento in pygame.event.get():

        #Evento: Cerrar la ventana.
        if evento.type == pygame.QUIT:
            ejecutando = False

        #Evento: Tecla presionada
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio = -0.3
            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0.3
            if evento.key == pygame.K_SPACE:
                if not bala_visible:
                    sonido_bala = mixer.Sound('disparo.mp3')
                    sonido_bala.play()
                    bala_x = jugador_x
                    disparar_bala(bala_x, bala_y)

        #Evento: Tecla liberada
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0 #QUE YA NO SE MUEVA

    #3 MODIFICAR POSICIONES (LÓGICA DEL JUEGO)

    #Movimiento del jugador y control de límites.
    jugador_x = jugador_x + jugador_x_cambio
    if jugador_x <=0:
        jugador_x = 0
    elif jugador_x >= 736: #800 (ancho de mi pantalla) - 64 ( ancho de mi navesita) = 736
        jugador_x = 736


    #Movimiento de los enemigos (recorriendo la lista de los enemigos)
    for e in range(cantidad_enemigos):
        #Condición de FIN DE JUEGO
        if enemigo_y[e] > 500: #Si el enemigo llega al fondo ( hasta abajo)
            for k in range(cantidad_enemigos):
                enemigo_y[k]= 1000 #Mueve a todos los enemigos fuera de la pantalla
            texto_final()
            break #Sale del bucle de enemigos

    # Mover enemigo
        enemigo_x[e] = enemigo_x[e] + enemigo_x_cambio[e]

    #Limites de los enemigos
        if enemigo_x[e] <=0:
            enemigo_x_cambio[e] = 0.1
            enemigo_y[e] = enemigo_y[e] + enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.1
            enemigo_y[e] = enemigo_y[e] + enemigo_y_cambio[e]

    #Comprobar colisiones
        colision = hay_colision(enemigo_x[e], enemigo_y[e], bala_x, bala_y)
        if colision and bala_visible:
            sonido_colision = mixer.Sound('Golpe.mp3')
            sonido_colision.play()
            bala_y = 500
            bala_visible = False
            puntaje = puntaje + 1
            #Reaparición de enemigos
            enemigo_x[e] = random.randint(0, 736)
            enemigo_y[e] = random.randint(50, 200)

        enemigos(enemigo_x[e], enemigo_y[e], e)

        #Movimiento de la bala
        if bala_y <= -64: #Si la bala sale de la pantalla por arriba
            bala_y = 500
            bala_visible = False

        if bala_visible:
            disparar_bala(bala_x, bala_y)
            bala_y =  bala_y - bala_y_cambio



    mostrar_puntaje(texto_x, texto_y)
    jugador(jugador_x, jugador_y)
    pygame.display.update() #ACTUALIZAR LA PANTALLA EN CADA ITERACIÓN

pygame.quit() #Cerrar pygame correctamente
