import pygame
from constantes import *

class Personaje:
    def __init__(self, x, y, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        
        # 1. AJUSTA AQUÍ EL NÚMERO DE CUADROS DE TUS IMÁGENES
        columnas_idle = 4  # Cuántos monitos vienen en Idle.png
        columnas_run = 8   # Cuántos monitos vienen en Run.png (o usa "Walk.png")
        
        # 2. CARGAR LISTAS DE ANIMACIONES
        self.animacion_idle = self.cortar_hoja("Idle.png", columnas_idle)
        self.animacion_run = self.cortar_hoja("Run.png", columnas_run) 
        
        # 3. ESTADOS DE ANIMACIÓN
        self.animacion_actual = self.animacion_idle
        self.frame_actual = 0
        
        # Control de tiempo para cambiar de cuadro (en milisegundos)
        self.ultima_actualizacion = pygame.time.get_ticks()
        self.velocidad_animacion = 100 # Tiempo entre cuadros (menor número = más rápido)
        
        # Orientación y movimiento
        self.mirando_derecha = True
        self.velocidad = 6
        
        # Definir el rectángulo de posición en base al primer frame
        self.rect = self.animacion_actual[self.frame_actual].get_rect()
        self.rect.topleft = (x, y)

    def cortar_hoja(self, ruta_imagen, columnas):
        """Función auxiliar que recorta la tira de imágenes y devuelve una lista"""
        lista_cuadros = []
        hoja = pygame.image.load(ruta_imagen).convert_alpha()
        
        ancho_sprite = hoja.get_width() // columnas
        alto_sprite = hoja.get_height()
        
        for i in range(columnas):
            # Calcular la posición X de cada cuadro en la tira
            x = i * ancho_sprite
            cuadro = hoja.subsurface(pygame.Rect(x, 0, ancho_sprite, alto_sprite))
            # Escalar el cuadro al tamaño del juego
            cuadro_escalado = pygame.transform.scale(cuadro, (self.ancho, self.alto))
            lista_cuadros.append(cuadro_escalado)
            
        return lista_cuadros

    def mover(self, dx, dy):
        # Detectar hacia dónde mira el personaje para voltear el sprite
        if dx > 0:
            self.mirando_derecha = True
        elif dx < 0:
            self.mirando_derecha = False

        # Cambiar entre animación de correr o quieto
        if dx != 0 or dy != 0:
            self.animacion_actual = self.animacion_run  # Si se mueve, corre
        else:
            self.animacion_actual = self.animacion_idle # Si no, se queda quieto

        # Mover el rectángulo
        self.rect.x += dx * self.velocidad
        self.rect.y += dy * self.velocidad

        # LÍMITES DE PANTALLA
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.right > ANCHO: self.rect.right = ANCHO
        if self.rect.top < 0: self.rect.top = 0
        if self.rect.bottom > ALTO: self.rect.bottom = ALTO

    def actualizar_animacion(self):
        """Avanza los cuadros de la animación usando el reloj de Pygame"""
        tiempo_ahora = pygame.time.get_ticks()
        
        # Si ya pasó el tiempo suficiente, cambiamos de cuadro
        if tiempo_ahora - self.ultima_actualizacion > self.velocidad_animacion:
            self.frame_actual += 1
            self.ultima_actualizacion = tiempo_ahora
            
            # Si llegamos al final de la lista de imágenes, volvemos al inicio (bucle)
            if self.frame_actual >= len(self.animacion_actual):
                self.frame_actual = 0

    def dibujar(self, screen):
        # Primero actualizamos qué cuadro toca mostrar
        self.actualizar_animacion()
        
        # Si el personaje va a reiniciar su animación en un cambio de estado
        if self.frame_actual >= len(self.animacion_actual):
            self.frame_actual = 0
            
        sprite_a_dibujar = self.animacion_actual[self.frame_actual]
        
        # Voltear horizontalmente el sprite si camina hacia la izquierda
        if not self.mirando_derecha:
            sprite_a_dibujar = pygame.transform.flip(sprite_a_dibujar, True, False)
            
        # Dibujar en pantalla
        screen.blit(sprite_a_dibujar, self.rect)