import pygame
from src.player import Player
from src.portal import Portal


class Map01:
    def __init__(self):
        self.player = Player()
        self.portals = [Portal()]

    def update(self, dt):
        self.player.update(dt)

    def draw(self, screen):
        self.draw_grid(screen)

        self.player.draw(screen)

        for portal in self.portals:
            portal.draw(screen, self.player)

    def handle_interaction(self):
        for portal in self.portals:
            if portal.check_collision(self.player):
                portal.interact()

    def draw_grid(self, screen):
        tile_size = 64

        for row in range(12):
            for col in range(20):
                pygame.draw.rect(
                    screen,
                    (50, 50, 50),
                    (col * tile_size, row * tile_size, tile_size, tile_size),
                    1
                )