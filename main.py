import pygame
from constantes import *
from botones import Boton
from personaje import Personaje 

# =========================
# INICIAR PYGAME
# =========================
pygame.init()


# =========================
# VENTANA
# =========================
screen = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption(TITULO)
clock = pygame.time.Clock()
done = False


# =========================
# ESTADO DEL JUEGO
# =========================
# Puede ser "MENU" o "JUEGO"
estado = "MENU"


# =========================
# FONDOS DEL JUEGO
# =========================
# Fondo del Menú Principal
background_menu = pygame.image.load("iiii.png").convert()
background_menu = pygame.transform.scale(background_menu, (ANCHO, ALTO))

# Fondo para el Nivel de Juego (castle.png)
background_juego = pygame.image.load("castle.png").convert()
background_juego = pygame.transform.scale(background_juego, (ANCHO, ALTO))


# =========================
# CARGAR IMAGEN PARA LOS BOTONES
# =========================
img_boton_base = pygame.image.load("primeee.png").convert_alpha()


# =========================
# BOTONES (PANTALLA MENÚ)
# =========================
boton_jugar = Boton(480, 430, 320, 120, "JUGAR", img_boton_base)
boton_salir = Boton(480, 580, 320, 120, "SALIR", img_boton_base)


# =========================
# INSTANCIA DEL PERSONAJE
# =========================
# Lo creamos en el centro aproximado de la pantalla con un tamaño de 80x80
personaje = Personaje(640, 540, 80, 80) 


# =========================
# LOOP PRINCIPAL
# =========================
while not done:

    # Capturamos el estado continuo del teclado para el movimiento WSAD
    keys = pygame.key.get_pressed() 

    # Variables de dirección (dx = horizontal, dy = vertical)
    dx = 0
    dy = 0


    # 1. CAPTURA DE EVENTOS (Clicks y teclas únicas)
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            done = True

        # Eventos en el MENÚ
        if estado == "MENU":
            if boton_jugar.click(event):
                estado = "JUEGO"

            if boton_salir.click(event):
                done = True
                
        # Eventos en el JUEGO
        elif estado == "JUEGO":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    estado = "MENU"


    # 2. ACTUALIZACIÓN DE LÓGICA (Solo si estamos jugando)
    if estado == "JUEGO":
        if keys[pygame.K_a]: # Izquierda
            dx = -1
        if keys[pygame.K_d]: # Derecha
            dx = 1
        if keys[pygame.K_w]: # Arriba
            dy = -1
        if keys[pygame.K_s]: # Abajo
            dy = 1
            
        # Movemos al personaje según las teclas presionadas
        personaje.mover(dx, dy)


    # 3. DIBUJAR EN PANTALLA
    if estado == "MENU":
        screen.blit(background_menu, (0, 0))
        boton_jugar.dibujar(screen)
        boton_salir.dibujar(screen)
        
    elif estado == "JUEGO":
        # Dibujamos el fondo del castillo
        screen.blit(background_juego, (0, 0))
        
        # Dibujamos el sprite del personaje encima del fondo
        personaje.dibujar(screen)


    # =========================
    # ACTUALIZACIÓN DE VENTANA
    # =========================
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()