import pygame
import sys
from systems import controls
from systems.common import SCREEN_SIZE
from entities.player import Player

pygame.init()

pygame.display.set_caption("Kirby Maker")

icon = pygame.image.load("icon.ico")
pygame.display.set_icon(icon)

canvas = pygame.Surface(SCREEN_SIZE)
window = pygame.display.set_mode((480, 320), pygame.RESIZABLE)

clock = pygame.time.Clock()

player = Player(name="kirby")

def process(delta:float):
    player.process(delta)

def draw():
    canvas.fill((30,30,40))

    player.draw(canvas)

def display_canvas():
    window_w, window_h = window.get_size()

    scale = min(
        window_w / int(SCREEN_SIZE[0]),
        window_h / int(SCREEN_SIZE[1])
    )

    scaled_w = int(SCREEN_SIZE[0] * scale)
    scaled_h = int(SCREEN_SIZE[1] * scale)

    scaled_canvas = pygame.transform.scale(
        canvas,
        (scaled_w,scaled_h)
    )

    x = (window_w - scaled_w) // 2
    y = (window_h - scaled_h) // 2

    window.fill((0,0,0))
    window.blit(scaled_canvas,(x,y))

while True:
    delta = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    controls.update()
    process(delta)
    draw()
    display_canvas()
    
    pygame.display.update()
