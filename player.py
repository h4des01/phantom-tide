import pygame
from constants import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = PLAYER_SIZE
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        pygame.draw.circle(self.image, GOLD,
            (self.size // 2, self.size // 2), self.size // 2)
        self.rect = self.image.get_rect(center=(60, 300))
        self.has_artifact = False

    def reset(self):
        self.rect.center = (60, 300)
        self.has_artifact = False

    def update(self, keys, arena):
        dx, dy = 0, 0
        if keys[pygame.K_LEFT]  or keys[pygame.K_a]: dx = -PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx =  PLAYER_SPEED
        if keys[pygame.K_UP]    or keys[pygame.K_w]: dy = -PLAYER_SPEED
        if keys[pygame.K_DOWN]  or keys[pygame.K_s]: dy =  PLAYER_SPEED

        self.rect.x += dx
        if arena.collides(self.rect):
            self.rect.x -= dx

        self.rect.y += dy
        if arena.collides(self.rect):
            self.rect.y -= dy

    def draw(self, surface):
        surface.blit(self.image, self.rect)
        if self.has_artifact:
            pygame.draw.circle(surface, GOLD,
                (self.rect.centerx, self.rect.top - 8), 6)