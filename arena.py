import pygame
from constants import *

class Arena:
    def __init__(self):
        self.walls = []
        for (x, y, w, h) in WALLS:
            self.walls.append(pygame.Rect(x, y, w, h))

    def draw(self, surface):
        surface.fill(DARK_GRAY)
        for wall in self.walls:
            pygame.draw.rect(surface, MID_GRAY, wall)
            pygame.draw.rect(surface, BLACK, wall, 2)

        # Extraction zone
        ex, ey = EXTRACTION_POS
        pygame.draw.rect(surface, TEAL,
            (ex, ey, EXTRACTION_SIZE, EXTRACTION_SIZE), 3)
        font = pygame.font.SysFont(None, 20)
        label = font.render("EXTRACT", True, TEAL)
        surface.blit(label, (ex, ey - 18))

    def collides(self, rect):
        return any(wall.colliderect(rect) for wall in self.walls)