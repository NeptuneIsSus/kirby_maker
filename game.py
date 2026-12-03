import pygame
import sys
from systems import controls

pygame.init()

pygame.display.set_caption("Kirby Maker")

icon = pygame.image.load("icon.ico")
pygame.display.set_icon(icon)

window = pygame.display.set_mode((640, 480))

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    controls.update()

    pygame.display.update()
    clock.tick(60)