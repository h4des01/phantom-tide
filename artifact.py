import pygame
from constants import *

class Artifact(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = 16
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, GOLD, [
            (8, 0), (16, 16), (0, 16)
        ])
        self.rect = self.image.get_rect(center=ARTIFACT_POS)
        self.active = True

    def respawn(self):
        self.rect.center = ARTIFACT_POS
        self.active = True

    def draw(self, surface):
        if self.active:
            surface.blit(self.image, self.rect)