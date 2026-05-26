import pygame
import sys
import math
from constants import *
from arena import Arena
from player import Player
from guard import Guard
from artifact import Artifact
from audio import AudioManager
from ui import draw_ui, draw_game_over, draw_start, draw_atmosphere, draw_stealth_familiar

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

def get_layout(round_num):
    index = ((round_num - 1) // 1) % len(ARENA_LAYOUTS)
    return ARENA_LAYOUTS[index]

def get_artifact_pos(round_num):
    index = (round_num - 1) % len(ARTIFACT_POSITIONS)
    return ARTIFACT_POSITIONS[index]

def reset_round(round_num):
    layout       = get_layout(round_num)
    artifact_pos = get_artifact_pos(round_num)
    player       = Player()
    guards       = make_guards(round_num)
    artifact     = Artifact(artifact_pos)
    arena        = Arena(layout)
    return player, guards, artifact, arena

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Phantom Tide")
    clock  = pygame.time.Clock()
    audio  = AudioManager()
    audio.start_ambience()

    state      = "start"
    score      = 0
    round_num  = 1
    detection  = 0.0

    player, guards, artifact, arena = reset_round(round_num)

    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if state == "start" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    state = "playing"

            if state == "gameover" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    score, round_num, detection = 0, 1, 0.0
                    player, guards, artifact, arena = reset_round(round_num)
                    audio.reset_death()
                    audio.stop_action_loops()
                    state = "playing"

        arena.draw(screen)

        if state == "start":
            draw_start(screen)

        elif state == "playing":
            keys = pygame.key.get_pressed()
            wants_move = (
                keys[pygame.K_LEFT] or keys[pygame.K_a] or
                keys[pygame.K_RIGHT] or keys[pygame.K_d] or
                keys[pygame.K_UP] or keys[pygame.K_w] or
                keys[pygame.K_DOWN] or keys[pygame.K_s]
            )
            old_pos = player.rect.topleft
            player.update(keys, arena)
            audio.update_footsteps(wants_move and player.rect.topleft != old_pos)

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
            audio.update_paranoia(detection)

            if detection >= 100:
                state = "gameover"
                audio.stop_action_loops()
                audio.play_death()

            ex, ey = EXTRACTION_POS
            extraction_rect = pygame.Rect(ex, ey, EXTRACTION_SIZE, EXTRACTION_SIZE)

            if artifact.active and player.rect.colliderect(artifact.rect):
                player.has_artifact = True
                artifact.active = False

            if player.has_artifact and player.rect.colliderect(extraction_rect):
                audio.play_success()
                score     += 1
                round_num += 1
                detection  = 0.0
                audio.update_paranoia(detection)
                audio.update_footsteps(False)
                player, guards, artifact, arena = reset_round(round_num)

            artifact.draw(screen)
            # Pulsing ghostly extraction outline matching the cursed aesthetic
            pulse_alpha = int(130 + 55 * math.sin(pygame.time.get_ticks() / 140.0))
            glow_rect_surf = pygame.Surface((extraction_rect.w, extraction_rect.h), pygame.SRCALPHA)
            pygame.draw.rect(glow_rect_surf, (45, 195, 205, pulse_alpha), (0, 0, extraction_rect.w, extraction_rect.h), 2, border_radius=4)
            screen.blit(glow_rect_surf, extraction_rect.topleft)

            for guard in guards:
                guard.draw(screen)
            player.draw(screen)

            draw_atmosphere(screen, player, guards, detection)
            draw_stealth_familiar(screen, player, detection)
            draw_ui(screen, detection, score, round_num)

        elif state == "gameover":
            audio.update_footsteps(False)
            draw_game_over(screen, score)

        pygame.display.flip()

if __name__ == "__main__":
    main()
