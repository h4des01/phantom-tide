import pygame
from constants import *

class Arena:
    def __init__(self, layout=None):
        wall_data = layout if layout else WALLS
        self.walls = [pygame.Rect(x, y, w, h) for (x, y, w, h) in wall_data]

    def draw(self, surface):
        surface.fill(DARK_GRAY)
        for wall in self.walls:
            pygame.draw.rect(surface, MID_GRAY, wall)
            pygame.draw.rect(surface, BLACK, wall, 2)

        ex, ey = EXTRACTION_POS
        pygame.draw.rect(surface, TEAL,
            (ex, ey, EXTRACTION_SIZE, EXTRACTION_SIZE), 3)
        font = pygame.font.SysFont(None, 20)
        label = font.render("EXTRACT", True, TEAL)
        surface.blit(label, (ex, ey - 18))

    def collides(self, rect):
        return any(wall.colliderect(rect) for wall in self.walls)