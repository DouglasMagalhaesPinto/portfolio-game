import pygame


class Player:

    def __init__(self):
        self.x = 100
        self.y = 100

        self.width = 50
        self.height = 50

        self.speed = 400  # pixels per second

        self.color = (255, 0, 0)

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.y -= self.speed * dt

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.y += self.speed * dt

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.x -= self.speed * dt

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.x += self.speed * dt

        # screen limits
        self.x = max(0, min(self.x, 1280 - self.width))
        self.y = max(0, min(self.y, 720 - self.height))

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            (self.x, self.y, self.width, self.height)
        )