import pygame
import math
from constants import *

class Artifact(pygame.sprite.Sprite):
    def __init__(self, pos=ARTIFACT_POS):
        super().__init__()
        self.size = 16
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, GOLD, [
            (8, 0), (16, 16), (0, 16)
        ])
        self.rect = self.image.get_rect(center=pos)
        self.active = True
        self.glow_surf = self._make_smooth_gradient(24, (230, 165, 50), max_alpha=130)

    def _make_smooth_gradient(self, radius, color, max_alpha=110):
        size = 32
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        center = size / 2.0
        for x in range(size):
            for y in range(size):
                dx = x - center + 0.5
                dy = y - center + 0.5
                dist = math.hypot(dx, dy)
                norm = dist / (size / 2.0)
                if norm < 1.0:
                    alpha = int(max_alpha * (1.0 - norm) * (1.0 - norm))
                    surf.set_at((x, y), (*color, alpha))
        return pygame.transform.smoothscale(surf, (radius * 2, radius * 2))

    def respawn(self):
        self.active = True

    def draw(self, surface):
        if self.active:
            now = pygame.time.get_ticks() / 1000
            cx, cy = self.rect.center
            pulse = 0.75 + 0.25 * math.sin(now * 4.0)
            
            # Pulse the smooth gold glow normally (no ugly red/blue circles)
            rad = int(24 * pulse)
            if rad > 0:
                scaled_glow = pygame.transform.smoothscale(self.glow_surf, (rad * 2, rad * 2))
                surface.blit(scaled_glow, (cx - rad, cy - rad))
            
            # Weathered brass container
            pygame.draw.rect(surface, (30, 18, 10), (cx - 10, cy - 8, 20, 16), border_radius=3)
            pygame.draw.rect(surface, GOLD, (cx - 10, cy - 8, 20, 16), 2, border_radius=3)
            
            # Iron bindings / straps
            pygame.draw.line(surface, (12, 10, 8), (cx - 5, cy - 8), (cx - 5, cy + 7), 1)
            pygame.draw.line(surface, (12, 10, 8), (cx + 4, cy - 8), (cx + 4, cy + 7), 1)
            
            # Cursed skull/face engraving inside
            pygame.draw.circle(surface, BONE, (cx, cy - 1), 3) # Head
            pygame.draw.rect(surface, BONE, (cx - 1.5, cy + 2, 3, 2)) # Jaw
            pygame.draw.circle(surface, RED, (cx - 1, cy - 1), 0.5) # Glowing red eye
            pygame.draw.circle(surface, RED, (cx + 1, cy - 1), 0.5)

