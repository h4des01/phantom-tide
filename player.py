import pygame
import math
from constants import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = PLAYER_SIZE
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        self.rect = pygame.Rect(0, 0, self.size, self.size)
        self.rect.center = (60, 300)
        self.has_artifact = False
        self.glow_surf = self._make_smooth_gradient(55, LANTERN_GLOW, max_alpha=110)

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
        now = pygame.time.get_ticks() / 1000
        cx, cy = self.rect.center
        bob = math.sin(now * 4.0) * 1.5

        # 1. Lantern Warm Glow (Static, Smoothly Interpolated & Blitted Normally)
        lx, ly = cx - 20, cy + 8
        surface.blit(self.glow_surf, (lx - 55, ly - 55))

        # 2. Character Shadow
        pygame.draw.ellipse(surface, (0, 0, 0, 120), (cx - 13, cy + 9, 26, 7))

        # 3. Explorer Coat (Tattered Leather Wood-Brown)
        coat_color = (66, 46, 32)
        coat_trim = (135, 96, 56)
        coat = [
            (cx - 9, cy - 2 + bob), (cx + 9, cy - 2 + bob),
            (cx + 12, cy + 18), (cx + 3, cy + 15),
            (cx - 3, cy + 18), (cx - 12, cy + 16)
        ]
        pygame.draw.polygon(surface, coat_color, coat)
        pygame.draw.polygon(surface, coat_trim, coat, 1)

        # Coat Details (Belt and buckle)
        pygame.draw.line(surface, (30, 24, 18), (cx - 10, cy + 8), (cx + 10, cy + 8), 3)
        pygame.draw.rect(surface, GOLD, (cx - 3, cy + 6, 6, 5), 1)

        # 4. Head and Face
        face_y = cy - 7 + int(bob)
        pygame.draw.circle(surface, (198, 146, 108), (cx, face_y), 5)
        # Red Headband
        pygame.draw.line(surface, RED, (cx - 5, face_y - 2), (cx + 5, face_y - 1), 2)
        # Eyepatch
        pygame.draw.circle(surface, BLACK, (cx - 2, face_y), 2)
        pygame.draw.line(surface, BLACK, (cx - 5, face_y - 1), (cx + 3, face_y + 1), 1)

        # 5. Tricorn Pirate Hat
        # Curved brim
        pygame.draw.ellipse(surface, (14, 18, 22), (cx - 13, face_y - 6, 26, 6))
        # Tricorn peaks
        pygame.draw.polygon(surface, (20, 24, 28), [
            (cx - 12, face_y - 3),
            (cx - 6, face_y - 10),
            (cx, face_y - 5),
            (cx + 6, face_y - 10),
            (cx + 12, face_y - 3),
            (cx, face_y - 1)
        ])
        pygame.draw.polygon(surface, GOLD, [
            (cx - 12, face_y - 3),
            (cx - 6, face_y - 10),
            (cx, face_y - 5),
            (cx + 6, face_y - 10),
            (cx + 12, face_y - 3),
            (cx, face_y - 1)
        ], 1)

        # 6. Carrying Lantern
        # Arm holding lantern
        pygame.draw.line(surface, (24, 30, 36), (cx - 9, cy + 1 + bob), (lx + 2, ly - 2), 2)
        # Lantern Brass Frame & Core
        pygame.draw.circle(surface, (255, 235, 170), (lx, ly), 2) # Light source flame
        pygame.draw.rect(surface, GOLD, (lx - 3, ly - 3, 6, 7), 1) # Lantern glass cage
        pygame.draw.line(surface, (12, 16, 20), (lx, ly - 5), (lx, ly - 3), 1) # Loop hanger

        # 7. Floating Relic indicator (when collected)
        if self.has_artifact:
            relic_y = cy - 25 + int(bob) + int(math.sin(now * 5.0) * 3)
            pygame.draw.circle(surface, GOLD, (cx, relic_y), 5)
            relic_glow = pygame.Surface((24, 24), pygame.SRCALPHA)
            pygame.draw.circle(relic_glow, (*GOLD, int(50 + 20 * math.sin(now * 6))), (12, 12), 10)
            surface.blit(relic_glow, (cx - 12, relic_y - 12), special_flags=pygame.BLEND_RGBA_ADD)

