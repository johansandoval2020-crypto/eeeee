import pygame

class Boton:
    # Ahora el __init__ acepta un parámetro más: 'imagen'
    def __init__(self, x, y, width, height, texto, imagen):
        self.rect = pygame.Rect(x, y, width, height)
        self.texto = texto
        
        # Guardamos la imagen y la escalamos automáticamente al tamaño del botón
        self.imagen = pygame.transform.scale(imagen, (width, height))
        
        self.font = pygame.font.SysFont("Times New Roman", 42, bold=True)

    def dibujar(self, screen):
        # 1. Dibujamos tu imagen de itch.io en la posición del botón
        screen.blit(self.imagen, (self.rect.x, self.rect.y))

        # 2. Renderizamos y centramos el texto automáticamente encima de la imagen
        BLANCO = (230, 230, 230)
        texto_render = self.font.render(self.texto, True, BLANCO)
        texto_rect = texto_render.get_rect(center=self.rect.center)
        
        screen.blit(texto_render, texto_rect)

    def click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False