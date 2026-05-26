import pygame
import math
import random
from constants import *

class Ripple:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 1.0
        self.max_radius = 8.0 + random.random() * 7.0
        self.speed = 0.12 + random.random() * 0.1
        self.alpha = 140

    def update(self):
        self.radius += self.speed
        self.alpha = max(0, int(140 * (1.0 - (self.radius / self.max_radius))))

    def draw(self, surface):
        if self.alpha > 0 and self.radius > 0:
            # Concentric water ripple drawn in perspective (ellipse)
            surf = pygame.Surface((int(self.radius * 2.4), int(self.radius * 0.8)), pygame.SRCALPHA)
            pygame.draw.ellipse(surf, (100, 185, 195, self.alpha), surf.get_rect(), 1)
            surface.blit(surf, (self.x - surf.get_width() // 2, self.y - surf.get_height() // 2))

class Drip:
    def __init__(self, x, y, target_y):
        self.x = x
        self.y = y
        self.target_y = target_y
        self.speed = 3.0 + random.random() * 1.5

    def update(self):
        self.y += self.speed
        return self.y >= self.target_y

    def draw(self, surface):
        # Draw falling raindrop line
        pygame.draw.line(surface, (120, 185, 195, 120), (self.x, int(self.y - 4)), (self.x, int(self.y)), 1)

class Ember:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-0.4, 0.4)
        self.vy = random.uniform(-0.9, -0.4)
        self.alpha = 255
        self.fade_speed = random.uniform(3, 5)
        self.size = random.uniform(1.2, 2.5)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.alpha = max(0, self.alpha - self.fade_speed)
        return self.alpha <= 0

    def draw(self, surface):
        if self.alpha > 0:
            color = (*LANTERN_GLOW, int(self.alpha))
            # Draw tiny glowing spark
            surf = pygame.Surface((int(self.size * 2), int(self.size * 2)), pygame.SRCALPHA)
            pygame.draw.circle(surf, color, (int(self.size), int(self.size)), int(self.size))
            surface.blit(surf, (int(self.x - self.size), int(self.y - self.size)))

class DustMote:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.vx = random.uniform(-0.15, 0.15)
        self.vy = random.uniform(-0.1, -0.04)
        self.size = random.uniform(1.0, 2.2)
        self.alpha = random.randint(25, 75)
        self.phase = random.uniform(0, 10)

    def update(self):
        self.x = (self.x + self.vx) % WIDTH
        self.y = (self.y + self.vy) % HEIGHT
        self.phase += 0.025

    def draw(self, surface):
        pulse_alpha = int(self.alpha * (0.5 + 0.5 * math.sin(self.phase)))
        color = (190, 220, 215, pulse_alpha)
        # Draw soft glowing dust mote
        surf = pygame.Surface((int(self.size * 2), int(self.size * 2)), pygame.SRCALPHA)
        pygame.draw.circle(surf, color, (int(self.size), int(self.size)), int(self.size))
        surface.blit(surf, (int(self.x - self.size), int(self.y - self.size)))


class Arena:
    def __init__(self, layout=None):
        wall_data = layout if layout else WALLS
        self.walls = [pygame.Rect(x, y, w, h) for (x, y, w, h) in wall_data]
        self.lanterns = [(92, 92), (708, 82), (118, 512), (650, 460), (390, 258)]
        
        # Puddles
        self.puddles = [
            pygame.Rect(235, 96, 74, 18),
            pygame.Rect(590, 214, 96, 22),
            pygame.Rect(83, 392, 86, 18),
            pygame.Rect(468, 506, 118, 24),
        ]
        
        # Leaks matched with puddles (ceiling x, target y)
        self.leaks = [
            (250, 105),
            (620, 225),
            (120, 401),
            (510, 518)
        ]
        
        self.debris = [
            pygame.Rect(92, 138, 38, 9), pygame.Rect(116, 150, 25, 7),
            pygame.Rect(608, 82, 58, 10), pygame.Rect(590, 96, 23, 7),
            pygame.Rect(220, 505, 64, 9), pygame.Rect(285, 492, 32, 8),
            pygame.Rect(505, 342, 46, 8), pygame.Rect(542, 356, 30, 7),
        ]

        # Particles
        self.ripples = []
        self.drips = []
        self.embers = []
        self.dust_motes = [DustMote() for _ in range(35)]

        # Smooth lantern light mask
        self.lantern_glow = self._make_smooth_gradient(35, LANTERN_GLOW, max_alpha=110)

        # Pre-render floor surface for performance optimization
        self.floor_surf = None
        self._pre_render_floor()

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

    def _pre_render_floor(self):
        self.floor_surf = pygame.Surface((WIDTH, HEIGHT))
        self.floor_surf.fill(DEEP_SEA)

        # 1. Horizontal Wood Planks
        for y in range(20, HEIGHT, 28):
            base = SHIP_PLANK if (y // 28) % 2 else SHIP_FLOOR
            # Deterministic color variation based on y coordinate
            r = max(0, min(255, base[0] + (y % 7) - 3))
            g = max(0, min(255, base[1] + (y % 5) - 2))
            b = max(0, min(255, base[2] + (y % 9) - 4))
            plank_color = (r, g, b)

            pygame.draw.rect(self.floor_surf, plank_color, (20, y, WIDTH - 40, 27))
            # Dark groove between planks
            pygame.draw.line(self.floor_surf, (20, 14, 10), (20, y), (WIDTH - 20, y), 1)

            # Wood Grain Lines
            for offset_y in (5, 11, 17, 23):
                grain_color = (max(0, plank_color[0] - 6), max(0, plank_color[1] - 5), max(0, plank_color[2] - 4))
                # Draw organic dashed lines to represent grain
                gx = 20
                while gx < WIDTH - 20:
                    length = 30 + (gx * 3 + offset_y * 11) % 70
                    pygame.draw.line(self.floor_surf, grain_color, (gx, y + offset_y), (gx + length, y + offset_y), 1)
                    gx += length + 15 + (gx + offset_y) % 45

            # Plank joints and rusty iron nails/bolts
            for x in range(42 + (y % 84), WIDTH - 40, 118):
                pygame.draw.line(self.floor_surf, (20, 14, 10), (x, y), (x, y + 27), 1)
                # Bolts
                pygame.draw.circle(self.floor_surf, (15, 10, 8), (x - 4, y + 4), 1.5)
                pygame.draw.circle(self.floor_surf, (15, 10, 8), (x - 4, y + 23), 1.5)
                pygame.draw.circle(self.floor_surf, (15, 10, 8), (x + 4, y + 4), 1.5)
                pygame.draw.circle(self.floor_surf, (15, 10, 8), (x + 4, y + 23), 1.5)

        # 2. Giant Faded Compass Rose Symbol in Floor Center
        cx, cy = WIDTH // 2, HEIGHT // 2
        sym_color = (22, 30, 36) # Faded dark tone
        pygame.draw.circle(self.floor_surf, sym_color, (cx, cy), 74, 1)
        pygame.draw.circle(self.floor_surf, sym_color, (cx, cy), 6, 1)
        # N/S/E/W main lines
        for dx, dy in ((0, -85), (0, 85), (-85, 0), (85, 0)):
            pygame.draw.line(self.floor_surf, sym_color, (cx, cy), (cx + dx, cy + dy), 1)
        # Compass pointers (faceted diamonds)
        pygame.draw.polygon(self.floor_surf, sym_color, [(cx, cy), (cx - 8, cy - 35), (cx, cy - 75)])
        pygame.draw.polygon(self.floor_surf, (14, 20, 24), [(cx, cy), (cx + 8, cy - 35), (cx, cy - 75)])
        # South
        pygame.draw.polygon(self.floor_surf, sym_color, [(cx, cy), (cx - 8, cy + 35), (cx, cy + 75)])
        pygame.draw.polygon(self.floor_surf, (14, 20, 24), [(cx, cy), (cx + 8, cy + 35), (cx, cy + 75)])
        # East
        pygame.draw.polygon(self.floor_surf, sym_color, [(cx, cy), (cx + 35, cy - 8), (cx + 75, cy)])
        pygame.draw.polygon(self.floor_surf, (14, 20, 24), [(cx, cy), (cx + 35, cy + 8), (cx + 75, cy)])
        # West
        pygame.draw.polygon(self.floor_surf, sym_color, [(cx, cy), (cx - 35, cy - 8), (cx - 75, cy)])
        pygame.draw.polygon(self.floor_surf, (14, 20, 24), [(cx, cy), (cx - 35, cy + 8), (cx - 75, cy)])

        # 3. Static Debris & Clutter (Planks/Boxes)
        for rect in self.debris:
            pygame.draw.rect(self.floor_surf, (56, 38, 24), rect)
            pygame.draw.rect(self.floor_surf, (20, 14, 10), rect, 1)
            pygame.draw.line(self.floor_surf, (120, 85, 52), rect.topleft, rect.topright, 1) # highlight

        # 4. Ships Wheels / Masts
        for sx, sy in [(706, 158), (132, 334), (512, 122)]:
            # Mast base (shadow & block)
            pygame.draw.rect(self.floor_surf, (15, 10, 8), (sx - 10, sy - 42, 20, 68))
            pygame.draw.line(self.floor_surf, (68, 52, 38), (sx, sy - 42), (sx, sy + 26), 2)
            # Wheel details
            pygame.draw.circle(self.floor_surf, (24, 20, 16), (sx, sy), 18, 2) # outer rim
            pygame.draw.circle(self.floor_surf, (12, 10, 8), (sx, sy), 4) # hub
            for i in range(8):
                angle = i * (math.pi / 4)
                wx = sx + int(math.cos(angle) * 22)
                wy = sy + int(math.sin(angle) * 22)
                pygame.draw.line(self.floor_surf, (58, 44, 32), (sx, sy), (wx, wy), 2) # spokes

        # 5. Coiled Rigging Ropes
        for rx, ry in [(704, 394), (185, 235), (570, 286)]:
            for r in (16, 12, 8, 4):
                pygame.draw.ellipse(self.floor_surf, (100, 82, 64), (rx - r, ry - int(r * 0.7), r * 2, int(r * 1.4)), 1)

        # 6. Blood Stains
        for bx, by in [(248, 370), (612, 526), (394, 88)]:
            blood_surf = pygame.Surface((30, 30), pygame.SRCALPHA)
            pygame.draw.circle(blood_surf, (*BLOOD_DARK, 140), (15, 15), 10)
            pygame.draw.circle(blood_surf, (*BLOOD_DARK, 180), (12, 17), 6)
            pygame.draw.circle(blood_surf, (*BLOOD_DARK, 160), (20, 11), 4)
            # Splatter droplets
            pygame.draw.line(blood_surf, (*BLOOD_DARK, 180), (15, 15), (28, 25), 1)
            pygame.draw.circle(blood_surf, (*BLOOD_DARK, 180), (28, 25), 1.5)
            pygame.draw.line(blood_surf, (*BLOOD_DARK, 180), (15, 15), (5, 8), 1)
            pygame.draw.circle(blood_surf, (*BLOOD_DARK, 180), (5, 8), 1.5)
            self.floor_surf.blit(blood_surf, (bx - 15, by - 15))

        # 7. Cursed Treasure Chests
        for cx, cy in [(92, 492), (628, 156), (302, 518)]:
            # Chest base
            pygame.draw.rect(self.floor_surf, (30, 20, 14), (cx - 24, cy - 17, 48, 34))
            pygame.draw.rect(self.floor_surf, (15, 10, 8), (cx - 24, cy - 17, 48, 34), 1)
            # Wood planks on chest
            pygame.draw.line(self.floor_surf, (15, 10, 8), (cx, cy - 17), (cx, cy + 17), 1)
            # Iron bindings on corners
            pygame.draw.rect(self.floor_surf, GOLD, (cx - 24, cy - 17, 6, 34), 1)
            pygame.draw.rect(self.floor_surf, GOLD, (cx + 18, cy - 17, 6, 34), 1)
            # Lock plate
            pygame.draw.rect(self.floor_surf, GOLD, (cx - 4, cy - 2, 8, 8))
            # Glowing red core/relichole
            pygame.draw.circle(self.floor_surf, (200, 30, 20), (cx, cy + 2), 2)

        # 8. Rusted Ship Anchors
        for ax, ay in [(214, 114), (606, 424)]:
            # Iron Anchor
            pygame.draw.line(self.floor_surf, (120, 110, 95), (ax, ay - 18), (ax, ay + 18), 3) # shank
            pygame.draw.line(self.floor_surf, (120, 110, 95), (ax - 12, ay - 12), (ax + 12, ay - 12), 2) # stock/crossbar
            pygame.draw.circle(self.floor_surf, (120, 110, 95), (ax, ay - 21), 4, 1) # ring
            # Flukes (crescent hooks at bottom)
            pygame.draw.arc(self.floor_surf, (120, 110, 95), (ax - 14, ay + 4, 28, 14), math.pi, 2 * math.pi, 2)
            pygame.draw.polygon(self.floor_surf, (120, 110, 95), [(ax - 14, ay + 4), (ax - 17, ay + 7), (ax - 12, ay + 9)]) # left point
            pygame.draw.polygon(self.floor_surf, (120, 110, 95), [(ax + 14, ay + 4), (ax + 17, ay + 7), (ax + 12, ay + 9)]) # right point

    def draw(self, surface):
        now = pygame.time.get_ticks() / 1000
        
        # 1. Blit Pre-rendered Wood Floor
        surface.blit(self.floor_surf, (0, 0))

        # 2. Dynamic Puddles with soft water shading
        for puddle in self.puddles:
            shimmer = 26 + int(14 * math.sin(now * 1.8 + puddle.x))
            puddle_surf = pygame.Surface(puddle.size, pygame.SRCALPHA)
            # base wet blue-green shading
            pygame.draw.ellipse(puddle_surf, (20, 60, 72, 100), puddle_surf.get_rect())
            # shimmer highlight reflection
            pygame.draw.ellipse(puddle_surf, (180, 150, 110, shimmer), (6, 2, puddle.w - 12, 6))
            surface.blit(puddle_surf, puddle)

        # 3. Ambient Moonlight Shafts Overlay (Cyan/blue gradient)
        # Create a beautiful translucent moonlight beam overlay
        moonlight = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        # Moonlight shafts coordinates (top-left to bottom-right)
        pygame.draw.polygon(moonlight, (40, 100, 130, 12), [(100, 20), (320, 20), (550, 580), (220, 580)])
        pygame.draw.polygon(moonlight, (40, 100, 130, 8), [(450, 20), (600, 20), (780, 480), (600, 580)])
        surface.blit(moonlight, (0, 0))

        # 4. Update and Draw Particles
        # Ceiling leaks dripping
        if random.random() < 0.022:
            leak = random.choice(self.leaks)
            self.drips.append(Drip(leak[0], 20, leak[1]))

        # Update drips
        for d in self.drips[:]:
            if d.update():
                # Hit water! Spawn ripple
                self.ripples.append(Ripple(d.x, d.target_y))
                self.drips.remove(d)
            else:
                d.draw(surface)

        # Update ripples
        for r in self.ripples[:]:
            r.update()
            if r.alpha <= 0:
                self.ripples.remove(r)
            else:
                r.draw(surface)

        # Update dust motes
        for m in self.dust_motes:
            m.update()
            m.draw(surface)

        # 5. Draw Walls
        for wall in self.walls:
            self._draw_wall(surface, wall)

        # 6. Ambient Depth shadow overlays near edges
        cold = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        # Vignette shadows on borders
        pygame.draw.rect(cold, (0, 0, 0, 80), (0, 0, WIDTH, HEIGHT), 20)
        surface.blit(cold, (0, 0))

        # 7. Draw wall-mounted lanterns and embers
        self._draw_lanterns(surface, now)

        # Update embers
        for e in self.embers[:]:
            if e.update():
                self.embers.remove(e)
            else:
                e.draw(surface)

        # 8. Draw Extraction Skiff Indicator
        ex, ey = EXTRACTION_POS
        extraction = pygame.Rect(ex, ey, EXTRACTION_SIZE, EXTRACTION_SIZE)
        
        # Draw a beautiful ghostly escape boat shape waiting
        pygame.draw.rect(surface, (10, 45, 42, 140), extraction, border_radius=4)
        # Pulsing skiff outline
        boat_pulse = int(22 * math.sin(now * 3.5))
        pygame.draw.rect(surface, (60, 200, 180, 160 + boat_pulse), extraction, 2, border_radius=4)
        
        # Tiny anchor emblem inside
        pygame.draw.line(surface, (90, 210, 190), (ex + 25, ey + 12), (ex + 25, ey + 38), 2)
        pygame.draw.line(surface, (90, 210, 190), (ex + 15, ey + 20), (ex + 35, ey + 20), 2)
        pygame.draw.circle(surface, (90, 210, 190), (ex + 25, ey + 10), 3, 1)
        pygame.draw.arc(surface, (90, 210, 190), (ex + 15, ey + 28, 20, 10), math.pi, 2 * math.pi, 2)
        
        font = pygame.font.SysFont("Georgia", 13, bold=True)
        label = font.render("EXTRACT", True, (90, 210, 190))
        surface.blit(label, (ex + 1, ey - 18))

    def collides(self, rect):
        return any(wall.colliderect(rect) for wall in self.walls)

    def _draw_wall(self, surface, wall):
        # Translucent drop shadow for depth
        shadow = wall.move(5, 6)
        shadow_surf = pygame.Surface((wall.w, wall.h), pygame.SRCALPHA)
        shadow_surf.fill((0, 0, 0, 110))
        surface.blit(shadow_surf, shadow.topleft)

        # Draw rot-wood bulkhead base
        pygame.draw.rect(surface, ROTTED_WOOD, wall)
        # Highlighted upper edges, shadowed lower edges (3D trim)
        pygame.draw.rect(surface, (140, 110, 80), wall, 1) # Highlight bevel outline
        pygame.draw.line(surface, (170, 145, 115), wall.topleft, wall.topright, 2) # Light highlight
        pygame.draw.line(surface, (170, 145, 115), wall.topleft, wall.bottomleft, 2)
        pygame.draw.line(surface, (35, 22, 14), wall.bottomleft, wall.bottomright, 2) # Deep shadow
        pygame.draw.line(surface, (35, 22, 14), wall.topright, wall.bottomright, 2)

        # Draw vertical paneling lines for wooden wall boards
        if wall.w >= wall.h:
            # Horizontal wall segments (draw vertical panels)
            for x in range(wall.left + 12, wall.right, 30):
                pygame.draw.line(surface, (35, 22, 14), (x, wall.top + 2), (x, wall.bottom - 2), 1)
                # Brass corner brackets at panels
                if (x - wall.left) % 60 == 0:
                    pygame.draw.rect(surface, (130, 100, 60), (x - 2, wall.top + 2, 4, 4))
                    pygame.draw.circle(surface, BLACK, (x, wall.top + 4), 1)
        else:
            # Vertical wall segments (draw horizontal panels)
            for y in range(wall.top + 12, wall.bottom, 30):
                pygame.draw.line(surface, (35, 22, 14), (wall.left + 2, y), (wall.right - 2, y), 1)
                # Brass panels
                if (y - wall.top) % 60 == 0:
                    pygame.draw.rect(surface, (130, 100, 60), (wall.left + 2, y - 2, 4, 4))
                    pygame.draw.circle(surface, BLACK, (wall.left + 4, y), 1)

    def _draw_lanterns(self, surface, now):
        for i, (x, y) in enumerate(self.lanterns):
            pulse = 0.84 + 0.16 * math.sin(now * 5.0 + i * 2.1)
            
            # Emit ember particles occasionally
            if random.random() < 0.012:
                # Spawn ember from lantern coordinates (x, y)
                self.embers.append(Ember(x + random.uniform(-2, 2), y + random.uniform(-4, 2)))

            # Smooth radial glow blitted normally
            rad = int(35 * pulse)
            if rad > 0:
                scaled_glow = pygame.transform.smoothscale(self.lantern_glow, (rad * 2, rad * 2))
                surface.blit(scaled_glow, (x - rad, y - rad))
            
            # Lantern mount bracket
            pygame.draw.line(surface, (15, 12, 10), (x, y - 14), (x, y - 10), 2)
            pygame.draw.circle(surface, (45, 30, 15), (x, y - 15), 3) # Hook peg
            
            # Brass cage body
            pygame.draw.rect(surface, (40, 26, 12), (x - 5, y - 10, 10, 16))
            pygame.draw.rect(surface, GOLD, (x - 5, y - 10, 10, 16), 1)
            # Glowing core flame
            pygame.draw.circle(surface, (255, 205, 120), (x, y - 1), 3)
