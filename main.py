import pygame
import sys
from constants import *
from arena import Arena
from player import Player
from guard import Guard
from artifact import Artifact
from ui import draw_ui, draw_game_over, draw_start

def make_guards(round_num):
    speed  = GUARD_BASE_SPEED  + GUARD_SPEED_INC  * (round_num - 1)
    vision = GUARD_VISION_RANGE + GUARD_VISION_RANGE_INC * (round_num - 1)
    guards = [
        Guard(200, 200, [(200, 200), (500, 200)], speed, vision),
        Guard(400, 400, [(400, 400), (400, 150)], speed, vision),
    ]
    if round_num >= 3:
        guards.append(Guard(600, 300, [(600, 300), (250, 500)], speed, vision))
    if round_num >= 5:
        guards.append(Guard(350, 500, [(350, 500), (650, 150)], speed, vision))
    return guards

def reset_round(round_num):
    player   = Player()
    guards   = make_guards(round_num)
    artifact = Artifact()
    return player, guards, artifact

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("The Endless Heist")
    clock  = pygame.time.Clock()
    arena  = Arena()

    state      = "start"   # start | playing | gameover
    score      = 0
    round_num  = 1
    detection  = 0.0

    player, guards, artifact = reset_round(round_num)

    while True:
        dt = clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if state == "start" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    state = "playing"

            if state == "gameover" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    score, round_num, detection = 0, 1, 0.0
                    player, guards, artifact = reset_round(round_num)
                    state = "playing"

        # ── Draw arena always as background ──
        arena.draw(screen)

        if state == "start":
            draw_start(screen)

        elif state == "playing":
            keys = pygame.key.get_pressed()
            player.update(keys, arena)

            # Guard update & detection
            seen = False
            for guard in guards:
                guard.update()
                if guard.can_see(player):
                    seen = True
                    guard.alert = True
                else:
                    guard.alert = False

            if seen:
                detection = min(100, detection + DETECTION_FILL_RATE)
            else:
                detection = max(0, detection - DETECTION_DRAIN_RATE)

            if detection >= 100:
                state = "gameover"

            # Artifact pickup
            ex, ey = EXTRACTION_POS
            extraction_rect = pygame.Rect(ex, ey, EXTRACTION_SIZE, EXTRACTION_SIZE)

            if (artifact.active and
                    player.rect.colliderect(artifact.rect)):
                player.has_artifact = True
                artifact.active = False

            # Extraction
            if (player.has_artifact and
                    player.rect.colliderect(extraction_rect)):
                score     += 1
                round_num += 1
                detection  = 0.0
                player, guards, artifact = reset_round(round_num)

            # Draw everything
            artifact.draw(screen)
            pygame.draw.rect(screen, TEAL, extraction_rect, 3)

            for guard in guards:
                guard.draw(screen)
            player.draw(screen)

            draw_ui(screen, detection, score, round_num)

        elif state == "gameover":
            draw_game_over(screen, score)

        pygame.display.flip()

if __name__ == "__main__":
    main()