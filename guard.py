import pygame
import math
from constants import *

class Guard(pygame.sprite.Sprite):
    def __init__(self, x, y, waypoints, speed=None, vision=None):
        super().__init__()
        self.size = 18
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        pygame.draw.circle(self.image, RED,
            (self.size // 2, self.size // 2), self.size // 2)
        self.rect = self.image.get_rect(center=(x, y))
        self.waypoints = waypoints
        self.wp_index = 0
        self.speed = speed if speed else GUARD_BASE_SPEED
        self.vision_range = vision if vision else GUARD_VISION_RANGE
        self.alert = False

    def update(self):
        target = self.waypoints[self.wp_index]
        tx, ty = target
        cx, cy = self.rect.centerx, self.rect.centery
        dx, dy = tx - cx, ty - cy
        dist = math.hypot(dx, dy)

        if dist < 4:
            self.wp_index = (self.wp_index + 1) % len(self.waypoints)
        else:
            self.rect.x += int(self.speed * dx / dist)
            self.rect.y += int(self.speed * dy / dist)

    def can_see(self, player):
        dist = math.hypot(
            self.rect.centerx - player.rect.centerx,
            self.rect.centery - player.rect.centery
        )
        return dist < self.vision_range

    def draw(self, surface):
        surface.blit(self.image, self.rect)

        # Vision range circle
        pygame.draw.circle(surface, RED,
            self.rect.center, self.vision_range, 1)

        # Exclamation mark when alert
        if self.alert:
            font = pygame.font.SysFont(None, 28)
            mark = font.render("!", True, ORANGE)
            surface.blit(mark, (self.rect.centerx - 4, self.rect.top - 20))