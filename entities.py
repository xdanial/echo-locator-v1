import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    # Class representing the player
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 5

    def update(self):
        # Manages player movement and screen boundaries
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed

        # Keep the player on the screen
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

class Obstacle(pygame.sprite.Sprite):
    # Class for invisible obstacles
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(OBSTACLE_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.reveal_timer = 0 # Tiempo que permanece visible

    def reveal(self):
        # Makes the obstacle visible for a short period (60 frames)
        self.reveal_timer = 60

    def update(self):
        # Reduces the visibility timer in each frame 
        if self.reveal_timer > 0:
            self.reveal_timer -= 1

class Target(pygame.sprite.Sprite):
    # The goal the player must reach.
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(TARGET_COLOR)
        self.rect = self.image.get_rect(topleft=(x, y))