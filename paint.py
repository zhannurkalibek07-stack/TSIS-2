import pygame
import sys
from datetime import datetime

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Paint")
clock = pygame.time.Clock()

color = (255, 255, 255) # Белый по умолчанию
brush_size = 2 # 1: 2px, 2: 5px, 3: 10px
current_tool = 'pencil'

screen.fill((0, 0, 0)) # Черный фон

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # Переключение размера кисти
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1: brush_size = 2
            if event.key == pygame.K_2: brush_size = 5
            if event.key == pygame.K_3: brush_size = 10
            if event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                filename = f"canvas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                pygame.image.save(screen, filename)
                print(f"Сохранено: {filename}")
                
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()