import pygame
import os

pygame.init()

pygame.display.set_caption("Dancing DVD Maxwell 🐈💿")

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
img = pygame.image.load(os.path.join(BASE_DIR, "maxwell.gif"))
x, y = 100, 100
dx, dy = 4, 3
flip = False

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    x += dx
    y += dy

    if x < 0 or x > 600:
        dx = -dx
        flip = not flip

    if y < 0 or y > 425:
        dy = -dy

    screen.fill((235, 235, 235))
    screen.blit(pygame.transform.flip(img, flip, False), (x, y))
    pygame.display.update()
    clock.tick(60)
