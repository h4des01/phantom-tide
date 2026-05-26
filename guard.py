import pygame
import math
import random
from constants import *

class Guard(pygame.sprite.Sprite):
    def __init__(self, x, y, waypoints, speed=None, vision=None):
        super().__init__()
        self.size = 18
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))
        self.waypoints = waypoints
        self.wp_index = 0
        self.speed = speed if speed else GUARD_BASE_SPEED
        self.vision_range = vision if vision else GUARD_VISION_RANGE
        self.alert = False
        self.seed = random.random() * 20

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
        now = pygame.time.get_ticks() / 1000
        cx, cy = self.rect.center
        
        # Smooth bobbing hover animation for ghostly float
        hover_y = math.sin(now * 3.5 + self.seed * 3.0) * 4.5
        twitch = math.sin(now * 7.0 + self.seed) * 1.5
        
        # 1. Vision Range Redesign (Concentric, pulsing ghostly boundaries)
        vision = pygame.Surface((self.vision_range * 2, self.vision_range * 2), pygame.SRCALPHA)
        pulse = 0.94 + 0.06 * math.sin(now * 4.5 + self.seed)
        
        # Alert level color & alpha adjustments
        base_alpha = 24 if self.alert else 14
        line_alpha = 160 if self.alert else 80
        color = (200, 30, 20) if self.alert else (150, 45, 35)
        
        # Radial vision fill
        pygame.draw.circle(vision, (*color, base_alpha), (self.vision_range, self.vision_range), self.vision_range)
        # Main outer boundary (pulsing slightly)
        pygame.draw.circle(vision, (*color, line_alpha), (self.vision_range, self.vision_range), int(self.vision_range * pulse), 2)
        # Inner warning ring
        pygame.draw.circle(vision, (*color, int(line_alpha * 0.5)), (self.vision_range, self.vision_range), int(self.vision_range * 0.68 * pulse), 1)
        
        surface.blit(vision, (cx - self.vision_range, cy - self.vision_range))

        # 2. Dynamic Shadow on the floor (scales based on hover height)
        shadow_scale = 1.0 - (hover_y / 16.0)
        shadow_w = int(32 * shadow_scale)
        shadow_h = int(7 * shadow_scale)
        if shadow_w > 0 and shadow_h > 0:
            shadow_surf = pygame.Surface((62, 20), pygame.SRCALPHA)
            pygame.draw.ellipse(shadow_surf, (0, 0, 0, int(80 * shadow_scale)), (31 - shadow_w // 2, 10 - shadow_h // 2, shadow_w, shadow_h))
            surface.blit(shadow_surf, (cx - 31, cy + 18 - 10))

        # 3. Ghost Pirate Sprite (Translucent & Glowing Cyan)
        ghost_surf = pygame.Surface((64, 80), pygame.SRCALPHA)
        
        # Draw soft glowing aura behind the ghost pirate
        glow_alpha = int(35 + 15 * math.sin(now * 6.0 + self.seed))
        pygame.draw.circle(ghost_surf, (*GHOST_GLOW, glow_alpha), (32, 26 + int(hover_y)), 18)
        
        # Body colors (haunted cyan-teal and muted dark red)
        coat_color = (22, 54, 62, 190) # Semi-transparent ghostly coat
        sash_color = (130, 24, 28, 210)
        skin_color = (100, 200, 210, 220) # Ghost cyan skin
        
        # Arms (hovering/swaying)
        pygame.draw.line(ghost_surf, skin_color, (22, 34 + int(hover_y)), (10, 48 + int(hover_y + twitch)), 3)
        pygame.draw.line(ghost_surf, skin_color, (42, 34 + int(hover_y)), (54, 48 + int(hover_y - twitch)), 3)
        
        # Legs/Ghostly Wisps (floating tail instead of hard legs)
        wisps = [
            (22, 58 + int(hover_y)), (42, 58 + int(hover_y)),
            (36, 75 + int(hover_y + twitch)), (32, 68 + int(hover_y)),
            (28, 75 + int(hover_y - twitch))
        ]
        pygame.draw.polygon(ghost_surf, coat_color, wisps)
        
        # Tattered Captain Coat
        coat = [
            (32, 16 + int(hover_y)), 
            (44, 30 + int(hover_y + twitch)), 
            (40, 58 + int(hover_y)), 
            (32, 64 + int(hover_y)), 
            (24, 58 + int(hover_y)), 
            (20, 32 + int(hover_y))
        ]
        pygame.draw.polygon(ghost_surf, coat_color, coat)
        pygame.draw.polygon(ghost_surf, GHOST_CYAN, coat, 1) # Glowing outline
        
        # Sash / Belt
        pygame.draw.line(ghost_surf, sash_color, (22, 42 + int(hover_y)), (42, 42 + int(hover_y)), 3)
        
        # Head / Skull
        head_y = 14 + int(hover_y)
        pygame.draw.circle(ghost_surf, skin_color, (32, head_y), 7)
        
        # Tattered Tricorn Captain Hat
        pygame.draw.polygon(ghost_surf, (15, 20, 25), [
            (20, head_y - 2), (44, head_y - 2), (32, head_y - 12)
        ])
        pygame.draw.line(ghost_surf, GHOST_CYAN, (20, head_y - 2), (44, head_y - 2), 1)
        
        # Cyan Glowing Eyes (glow red when alert)
        eye_color = (255, 40, 30) if self.alert else (40, 240, 255)
        # Draw eyes and small aura
        pygame.draw.circle(ghost_surf, eye_color, (29, head_y), 2)
        pygame.draw.circle(ghost_surf, eye_color, (35, head_y), 2)
        
        # Blit translucent ghost to main screen
        surface.blit(ghost_surf, (cx - 32, cy - 40))

        # 4. Alert indicator
        if self.alert:
            font = pygame.font.SysFont(None, 28)
            mark = font.render("...", True, (255, 50, 40))
            surface.blit(mark, (cx - 9, self.rect.top - 28 + int(hover_y)))

