import math
import os
import pygame
import random
from constants import *

STEALTH_IMAGE = None
STEALTH_LOOKED_UP = False


def _load_stealth_image():
    global STEALTH_IMAGE, STEALTH_LOOKED_UP
    if STEALTH_LOOKED_UP:
        return STEALTH_IMAGE
    STEALTH_LOOKED_UP = True
    image_dir = os.path.join(os.path.dirname(__file__), "assets", "images")
    for filename in ("Stealth.png", "stealth.png"):
        path = os.path.join(image_dir, filename)
        if os.path.exists(path):
            loaded = pygame.image.load(path)
            try:
                STEALTH_IMAGE = loaded.convert_alpha()
            except pygame.error:
                STEALTH_IMAGE = loaded
            STEALTH_IMAGE.set_colorkey((0, 0, 0))
            break
    return STEALTH_IMAGE


def _scale_stealth_image(image, size):
    try:
        return pygame.transform.smoothscale(image, size)
    except ValueError:
        return pygame.transform.scale(image, size)


def _draw_animated_frog(surface, center, size, now, detection=0, phase=0, alpha=255, flip=False):
    frog = _load_stealth_image()
    if not frog:
        return

    alert = detection / 100
    hop = abs(math.sin(now * (2.2 + alert * 3.8) + phase))
    squash = 1.0 - hop * 0.08
    stretch = 1.0 + hop * 0.10
    width = max(8, int(size * (1.0 + hop * 0.06)))
    height = max(8, int(size * squash))
    y_offset = int(-hop * (5 + alert * 7))
    frog_frame = _scale_stealth_image(frog, (width, height))
    if flip:
        frog_frame = pygame.transform.flip(frog_frame, True, False)
    frog_frame.set_alpha(alpha)

    if int(now * (3.0 + alert * 8.0) + phase) % 5 == 0:
        blink = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.rect(blink, (8, 18, 6, 100), (int(width * 0.50), int(height * 0.22), int(width * 0.20), 2))
        frog_frame.blit(blink, (0, 0))

    angle = math.sin(now * 2.6 + phase) * (2 + alert * 5)
    frog_frame = pygame.transform.rotate(frog_frame, angle)
    rect = frog_frame.get_rect(center=(center[0], center[1] + y_offset))

    # Shadow on floor

    shadow = pygame.Surface((size + 14, 18), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow, (0, 0, 0, int(72 - hop * 28)), shadow.get_rect())
    surface.blit(shadow, shadow.get_rect(center=(center[0], center[1] + int(size * 0.42))))
    surface.blit(frog_frame, rect)


def draw_stealth_familiar(surface, player, detection):
    now = pygame.time.get_ticks() / 1000
    alert = detection / 100
    orbit_x = -31 + int(math.sin(now * 2.0) * (4 + alert * 5))
    orbit_y = 17 + int(math.cos(now * 2.8) * 3)
    center = (player.rect.centerx + orbit_x, player.rect.centery + orbit_y)
    
    # Draw the familiar frog
    _draw_animated_frog(surface, center, 32, now, detection, phase=1.4, alpha=235, flip=True)


def draw_atmosphere(surface, player, guards, detection):
    now = pygame.time.get_ticks() / 1000
    cool_tint = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    cool_tint.fill((8, 14, 22, 38)) # Haunted dark navy tint
    surface.blit(cool_tint, (0, 0))
    draw_fog_and_depth(surface, detection, now)
    draw_paranoia(surface, detection, now)
    draw_vignette(surface, detection)


def draw_fog_and_depth(surface, detection, now):
    # Drift ghost mist
    fog = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    for i in range(8):
        y = 48 + i * 68 + int(math.sin(now * 0.7 + i) * 12)
        x = int((now * (14 + i * 2) + i * 115) % (WIDTH + 300)) - 300
        # Ghost cyan-teal fog clouds
        pygame.draw.ellipse(fog, (35, 78, 86, 12), (x, y, 320, 42))
    
    # Shadow columns
    for x in (0, 768, 214, 486):
        pygame.draw.rect(fog, (0, 0, 0, 32), (x, 0, 42, HEIGHT))
    surface.blit(fog, (0, 0))

    # Floating ghost spores / glowing dust
    for i in range(22):
        px = (i * 37 + int(now * 11)) % WIDTH
        py = (i * 73 + int(math.sin(now * 1.2 + i) * 20)) % HEIGHT
        alpha = 32 + min(75, int(detection * 0.45))
        # Draw soft green/cyan ambient spore
        pygame.draw.circle(surface, (140, 220, 200, alpha), (px, py), 1.5)


def draw_paranoia(surface, detection, now):
    if detection <= 20:
        return
    intensity = detection / 100
    
    # Paranoia screen flashes
    if int(now * 10) % max(2, int(8 - intensity * 5)) == 0:
        flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        flash.fill((140, 10, 12, int(25 * intensity)))
        surface.blit(flash, (0, 0))

    # Ethereal horror lines scratching the edges of reality
    for i in range(int(6 + intensity * 24)):
        x = int((math.sin(now * 2.2 + i * 5.7) * 0.5 + 0.5) * WIDTH)
        y = int((i * 37 + now * 46) % HEIGHT)
        # Red scratches
        pygame.draw.line(surface, (170, 35, 30, int(42 * intensity)), (x, y), (x + 14, y - 4), 1)


def draw_vignette(surface, detection):
    vignette = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    edge = 60 + int(detection * 0.55)
    for i in range(40):
        alpha = int(edge * (i / 40) ** 2.2)
        pygame.draw.rect(vignette, (0, 0, 0, alpha), (i * 6, i * 4.5, WIDTH - i * 12, HEIGHT - i * 9), 1)
    pygame.draw.rect(vignette, (0, 0, 0, 50), (0, 0, WIDTH, HEIGHT), 20)
    surface.blit(vignette, (0, 0))


def draw_ui(surface, detection, score, round_num):
    # Immersive pirate parchment HUD
    font_serif = pygame.font.SysFont("Georgia", 16, bold=True)
    font_large = pygame.font.SysFont("Georgia", 22, bold=True)

    # 1. Top-Left: Paranoia Status Plaque
    px, py = 16, 14
    pw, ph = 296, 68
    
    # Background (dark aged parchment look)
    panel = pygame.Surface((pw, ph), pygame.SRCALPHA)
    panel.fill((30, 24, 18, 200)) # Dark parchment background
    
    # Weathered brass border
    pygame.draw.rect(panel, (130, 100, 60), panel.get_rect(), 2, border_radius=3)
    # Highlight inside border
    pygame.draw.rect(panel, (180, 150, 110), panel.get_rect().inflate(-2, -2), 1, border_radius=3)
    # Rivets at corners
    for rx, ry in [(4, 4), (pw - 6, 4), (4, ph - 6), (pw - 6, ph - 6)]:
        pygame.draw.circle(panel, (15, 12, 10), (rx, ry), 2)
        
    surface.blit(panel, (px, py))

    # Bone-white Skull indicator on the left
    sk_x, sk_y = px + 36, py + 34
    pygame.draw.circle(surface, BONE, (sk_x, sk_y - 2), 9) # Skull crown
    pygame.draw.rect(surface, BONE, (sk_x - 4, sk_y + 4, 8, 5)) # Jaw
    # Eye sockets
    pygame.draw.circle(surface, (20, 15, 12), (sk_x - 3, sk_y - 2), 2)
    pygame.draw.circle(surface, (20, 15, 12), (sk_x + 3, sk_y - 2), 2)
    # Teeth marks
    pygame.draw.line(surface, BLACK, (sk_x - 2, sk_y + 6), (sk_x - 2, sk_y + 8), 1)
    pygame.draw.line(surface, BLACK, (sk_x, sk_y + 6), (sk_x, sk_y + 8), 1)
    pygame.draw.line(surface, BLACK, (sk_x + 2, sk_y + 6), (sk_x + 2, sk_y + 8), 1)
    
    # Red glowing eyes if paranoid
    if detection > 0:
        eye_alpha = min(255, int(50 + (detection / 100) * 205))
        flicker = 0.8 + 0.2 * math.sin(pygame.time.get_ticks() / 60.0)
        pygame.draw.circle(surface, (255, 30, 20), (sk_x - 3, sk_y - 2), int(1.2 * flicker))
        pygame.draw.circle(surface, (255, 30, 20), (sk_x + 3, sk_y - 2), int(1.2 * flicker))

    # Paranoia Meter container
    bar_x, bar_y = px + 68, py + 26
    bar_w, bar_h = 206, 15
    pygame.draw.rect(surface, (18, 12, 8), (bar_x, bar_y, bar_w, bar_h), border_radius=2)
    
    # Pulsing crimson liquid fill
    fill_w = int((bar_w - 2) * (detection / 100))
    if fill_w > 0:
        pulse = 0.8 + 0.2 * math.sin(pygame.time.get_ticks() / 150.0)
        # Liquid color (dark blood red to glowing hot red)
        bar_color = (
            min(255, int(150 + (detection / 100) * 105)),
            max(10, int(35 - (detection / 100) * 25)),
            max(10, int(30 - (detection / 100) * 20))
        )
        pygame.draw.rect(surface, bar_color, (bar_x + 1, bar_y + 1, fill_w, bar_h - 2), border_radius=1)
        
        # Add tiny bubbling chemical sparks on high paranoia
        if detection > 50:
            for _ in range(int((detection - 50) / 10)):
                bx = bar_x + 2 + random.randint(0, fill_w - 4)
                by = bar_y + 2 + random.randint(0, bar_h - 6)
                pygame.draw.circle(surface, (255, 180, 80), (bx, by), 1)

    # Brass frame
    pygame.draw.rect(surface, (130, 100, 60), (bar_x, bar_y, bar_w, bar_h), 1, border_radius=2)

    # PARANOIA Label
    label = font_serif.render("PARANOIA", True, BONE)
    surface.blit(label, (px + 68, py + 46))


    # 2. Top-Right: Relic Counter & Deck Plaque
    rx, ry = WIDTH - 186, 14
    rw, rh = 170, 68
    
    # Background (parchment)
    s_panel = pygame.Surface((rw, rh), pygame.SRCALPHA)
    s_panel.fill((30, 24, 18, 200))
    pygame.draw.rect(s_panel, (130, 100, 60), s_panel.get_rect(), 2, border_radius=3)
    pygame.draw.rect(s_panel, (180, 150, 110), s_panel.get_rect().inflate(-2, -2), 1, border_radius=3)
    # Rivets
    for rx_pt, ry_pt in [(4, 4), (rw - 6, 4), (4, rh - 6), (rw - 6, rh - 6)]:
        pygame.draw.circle(s_panel, (15, 12, 10), (rx_pt, ry_pt), 2)
        
    surface.blit(s_panel, (rx, ry))

    # Cursed Compass/Coin relic symbol on left
    coin_x, coin_y = rx + 30, ry + 34
    pygame.draw.circle(surface, GOLD, (coin_x, coin_y), 11)
    pygame.draw.circle(surface, (30, 20, 10), (coin_x, coin_y), 11, 2)
    # Skull engraving inside coin
    pygame.draw.circle(surface, (30, 20, 10), (coin_x, coin_y - 2), 4)
    pygame.draw.rect(surface, (30, 20, 10), (coin_x - 2, coin_y + 1, 4, 3))
    # Glowing cyan core
    pygame.draw.circle(surface, GHOST_CYAN, (coin_x, coin_y - 2), 1.5)

    # Score Text
    score_txt = font_large.render(f"Relics: {score}", True, GOLD)
    surface.blit(score_txt, (rx + 52, ry + 15))

    # Round Text
    round_txt = font_serif.render(f"Deck: {round_num}", True, BONE)
    surface.blit(round_txt, (rx + 52, ry + 41))


def draw_game_over(surface, score):
    # Dark spooky blood-red vignette overlay
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((10, 4, 4, 215))
    surface.blit(overlay, (0, 0))

    font_title = pygame.font.SysFont("Georgia", 84, bold=True)
    font_med = pygame.font.SysFont("Georgia", 24, bold=True)
    font_small = pygame.font.SysFont("Georgia", 16, italic=True)

    # Pulsing red drop aura behind title
    pulse = 145 + int(35 * math.sin(pygame.time.get_ticks() / 120.0))
    title_glow = pygame.Surface((320, 120), pygame.SRCALPHA)
    pygame.draw.circle(title_glow, (180, 20, 15, int(pulse * 0.25)), (160, 60), 100)
    surface.blit(title_glow, (WIDTH // 2 - 160, HEIGHT // 2 - 150), special_flags=pygame.BLEND_RGBA_ADD)

    # Title
    txt1 = font_title.render("SEEN", True, RED)
    surface.blit(txt1, txt1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 90)))

    # Scroll board
    sw, sh = 380, 130
    scroll = pygame.Surface((sw, sh), pygame.SRCALPHA)
    scroll.fill((32, 24, 18, 230)) # Charred dark scroll
    pygame.draw.rect(scroll, (110, 85, 50), scroll.get_rect(), 2, border_radius=4)
    pygame.draw.rect(scroll, (160, 130, 90), scroll.get_rect().inflate(-2, -2), 1, border_radius=4)
    surface.blit(scroll, (WIDTH // 2 - sw // 2, HEIGHT // 2 - 15))

    # Relic report text
    txt2 = font_med.render(f"Relics Recovered: {score}", True, GOLD)
    txt3 = font_med.render("Press 'R' to wake again", True, WHITE)
    txt4 = font_small.render("The sea has claimed you... for now.", True, BONE)

    surface.blit(txt2, txt2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 15)))
    surface.blit(txt3, txt3.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))
    surface.blit(txt4, txt4.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 82)))


def draw_start(surface):
    # Dark mysterious ocean/haunted hold overlay
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((6, 10, 14, 235))
    surface.blit(overlay, (0, 0))

    # Ornate background ring decoration (Compass Rose silhouette)
    bg_decor = pygame.Surface((400, 400), pygame.SRCALPHA)
    pygame.draw.circle(bg_decor, (15, 25, 35, 75), (200, 200), 160, 2)
    pygame.draw.circle(bg_decor, (15, 25, 35, 75), (200, 200), 170, 1)
    for i in range(12):
        angle = i * (math.pi / 6)
        x1 = 200 + int(math.cos(angle) * 140)
        y1 = 200 + int(math.sin(angle) * 140)
        x2 = 200 + int(math.cos(angle) * 180)
        y2 = 200 + int(math.sin(angle) * 180)
        pygame.draw.line(bg_decor, (15, 25, 35, 75), (x1, y1), (x2, y2), 1)
    surface.blit(bg_decor, (WIDTH // 2 - 200, HEIGHT // 2 - 200))

    font_title = pygame.font.SysFont("Georgia", 64, bold=True)
    font_med = pygame.font.SysFont("Georgia", 22, italic=True)
    font_sm = pygame.font.SysFont("Georgia", 16, bold=True)
    font_prompt = pygame.font.SysFont("Georgia", 24, bold=True)

    # Ornate double line under title
    t1 = font_title.render("PHANTOM TIDE", True, GOLD)
    surface.blit(t1, t1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 75)))
    
    line_y = HEIGHT // 2 - 34
    pygame.draw.line(surface, (130, 100, 60), (WIDTH // 2 - 210, line_y), (WIDTH // 2 + 210, line_y), 2)
    pygame.draw.line(surface, (180, 150, 110), (WIDTH // 2 - 180, line_y + 3), (WIDTH // 2 + 180, line_y + 3), 1)
    # Diamond mark in line center
    pygame.draw.polygon(surface, GOLD, [
        (WIDTH // 2, line_y - 4), (WIDTH // 2 - 6, line_y + 1), (WIDTH // 2, line_y + 6), (WIDTH // 2 + 6, line_y + 1)
    ])

    # Spooky lore prompt
    t2 = font_med.render("The hold has been empty for years. It is not empty now.", True, GHOST_CYAN)
    surface.blit(t2, t2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 12)))

    # Instructions box (parchment backing)
    ib_w, ib_h = 390, 50
    ibox = pygame.Surface((ib_w, ib_h), pygame.SRCALPHA)
    ibox.fill((30, 24, 18, 140))
    pygame.draw.rect(ibox, (110, 85, 50), ibox.get_rect(), 1, border_radius=2)
    surface.blit(ibox, (WIDTH // 2 - ib_w // 2, HEIGHT // 2 + 45))

    t3 = font_sm.render("WASD or Arrow Keys to navigate shadows", True, BONE)
    surface.blit(t3, t3.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 70)))

    # Descend prompt (pulsing cyan-gold)
    pulse = 180 + int(75 * math.sin(pygame.time.get_ticks() / 160.0))
    t4 = font_prompt.render("Press ENTER to descend", True, (int(pulse * 0.7), pulse, int(pulse * 0.9)))
    surface.blit(t4, t4.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 130)))
