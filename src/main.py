import pygame
from managers.map_manager import MapManager

pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Portfolio Game")

clock = pygame.time.Clock()

map_manager = MapManager()

running = True

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                map_manager.handle_interaction()

    map_manager.update(dt)

    screen.fill((30, 30, 30))
    map_manager.draw(screen)

    pygame.display.update()

pygame.quit()