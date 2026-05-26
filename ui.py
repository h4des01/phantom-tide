import pygame
from constants import *

def draw_ui(surface, detection, score, round_num):
    font      = pygame.font.SysFont(None, 28)
    font_big  = pygame.font.SysFont(None, 36)

    # Detection bar background
    pygame.draw.rect(surface, MID_GRAY, (20, 20, 200, 20), border_radius=4)

    # Detection bar fill — color shifts red as it fills
    fill_w = int(2 * detection)
    bar_color = (
        min(255, int(detection * 2.55)),
        max(0, 200 - int(detection * 2)),
        40
    )
    if fill_w > 0:
        pygame.draw.rect(surface, bar_color,
            (20, 20, fill_w, 20), border_radius=4)

    pygame.draw.rect(surface, WHITE, (20, 20, 200, 20), 2, border_radius=4)

    label = font.render("PARANOIA", True, WHITE)
    surface.blit(label, (230, 20))

    # Score
    score_txt = font_big.render(f"Score: {score}", True, GOLD)
    surface.blit(score_txt, (WIDTH - 160, 15))

    # Round
    round_txt = font.render(f"Round {round_num}", True, WHITE)
    surface.blit(round_txt, (WIDTH - 160, 48))


def draw_game_over(surface, score):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    surface.blit(overlay, (0, 0))

    font_big  = pygame.font.SysFont(None, 80)
    font_med  = pygame.font.SysFont(None, 40)

    txt1 = font_big.render("CAUGHT!", True, RED)
    txt2 = font_med.render(f"Final Score: {score}", True, GOLD)
    txt3 = font_med.render("Press R to restart", True, WHITE)

    surface.blit(txt1, txt1.get_rect(center=(WIDTH//2, HEIGHT//2 - 60)))
    surface.blit(txt2, txt2.get_rect(center=(WIDTH//2, HEIGHT//2 + 10)))
    surface.blit(txt3, txt3.get_rect(center=(WIDTH//2, HEIGHT//2 + 55)))


def draw_start(surface):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 210))
    surface.blit(overlay, (0, 0))

    font_big = pygame.font.SysFont(None, 70)
    font_med = pygame.font.SysFont(None, 36)
    font_sm  = pygame.font.SysFont(None, 28)

    t1 = font_big.render("THE ENDLESS HEIST", True, GOLD)
    t2 = font_med.render("Steal the artifact. Reach the extraction zone.", True, WHITE)
    t3 = font_sm.render("WASD or Arrow Keys to move", True, MID_GRAY)
    t4 = font_med.render("Press ENTER to begin", True, TEAL)

    surface.blit(t1, t1.get_rect(center=(WIDTH//2, HEIGHT//2 - 100)))
    surface.blit(t2, t2.get_rect(center=(WIDTH//2, HEIGHT//2 - 30)))
    surface.blit(t3, t3.get_rect(center=(WIDTH//2, HEIGHT//2 + 20)))
    surface.blit(t4, t4.get_rect(center=(WIDTH//2, HEIGHT//2 + 80)))