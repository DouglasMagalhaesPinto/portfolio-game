import pygame


class Portal:

    def __init__(self):

        self.x = 500
        self.y = 300

        self.width = 64
        self.height = 64

        self.color = (0, 100, 255)

        self.font = pygame.font.SysFont(None, 36)

        self.show_message = False

    def check_collision(self, player):

        trigger_padding = 10

        player_rect = pygame.Rect(
            player.x,
            player.y,
            player.width,
            player.height
        )

        trigger_rect = pygame.Rect(
            self.x - trigger_padding,
            self.y - trigger_padding,
            self.width + (trigger_padding * 2),
            self.height + (trigger_padding * 2)
        )

        return player_rect.colliderect(trigger_rect)
    
    def get_rect(self):

        return pygame.Rect(
        self.x,
        self.y,
        self.width,
        self.height
        )

    def draw(self, screen, player):

        pygame.draw.rect(
            screen,
            self.color,
            (
                self.x,
                self.y,
                self.width,
                self.height
            )
        )

        if self.check_collision(player):
            text_surface = self.font.render(
            "Press E",
            True,
            (255, 255, 255)
        )

            screen.blit(text_surface, (20, 20))

        if self.show_message:
            message_surface = self.font.render(
            "Portal ativado",
            True,
            (255, 255, 0)
        )

            screen.blit(message_surface, (20, 60))

    def interact(self):
        self.show_message = True