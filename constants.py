WIDTH, HEIGHT = 800, 600
FPS = 60
TILE_SIZE = 40

# Colors
BLACK        = (0, 0, 0)
WHITE        = (220, 215, 200)       # slightly warmer white/parchment tone
DARK_GRAY    = (20, 24, 28)
MID_GRAY     = (80, 68, 55)
RED          = (180, 36, 32)
GREEN        = (35, 180, 35)
GOLD         = (210, 155, 60)        # weathered brass/gold
BLUE         = (20, 35, 52)
ORANGE       = (220, 110, 36)
TEAL         = (40, 130, 120)
DEEP_SEA     = (10, 14, 20)          # darker cinematic navy
SHIP_FLOOR   = (48, 36, 26)          # darker wood
SHIP_PLANK   = (66, 48, 34)          # weathered wood
WET_PLANK    = (30, 42, 45)
ROTTED_WOOD   = (96, 68, 44)
LANTERN_GLOW  = (230, 125, 48)
COLD_DARK     = (12, 22, 32)
BONE          = (140, 128, 105)
BLOOD_DARK    = (70, 8, 10)
GHOST_CYAN    = (45, 195, 205)       # ghostly pirate glow
GHOST_GLOW    = (25, 140, 160)


# Player
PLAYER_SPEED     = 3
PLAYER_SIZE      = 16

# Guard
GUARD_BASE_SPEED      = 1.5
GUARD_VISION_RANGE    = 150
GUARD_VISION_RANGE_INC = 15   # added per round
GUARD_SPEED_INC       = 0.3   # added per round

# Detection
DETECTION_FILL_RATE  = 0.9
DETECTION_DRAIN_RATE = 0.5

# Arena walls (x, y, width, height)
# Multiple arena layouts (walls change every 2 rounds)
ARENA_LAYOUTS = [
    # Layout 1 - original
    [
        (0,   0,   800, 20),
        (0,   580, 800, 20),
        (0,   0,   20,  600),
        (780, 0,   20,  600),
        (150, 100, 20,  200),
        (300, 300, 200, 20),
        (550, 100, 20,  250),
        (150, 420, 300, 20),
    ],
    # Layout 2 - cross shape
    [
        (0,   0,   800, 20),
        (0,   580, 800, 20),
        (0,   0,   20,  600),
        (780, 0,   20,  600),
        (200, 150, 200, 20),
        (400, 150, 20,  200),
        (200, 400, 20,  180),
        (450, 350, 200, 20),
        (600, 200, 20,  200),
    ],
    # Layout 3 - maze-like
    [
        (0,   0,   800, 20),
        (0,   580, 800, 20),
        (0,   0,   20,  600),
        (780, 0,   20,  600),
        (100, 100, 20,  300),
        (100, 100, 250, 20),
        (500, 200, 20,  300),
        (300, 400, 250, 20),
        (650, 100, 20,  250),
    ],
    # Layout 4 - scattered pillars
    [
        (0,   0,   800, 20),
        (0,   580, 800, 20),
        (0,   0,   20,  600),
        (780, 0,   20,  600),
        (150, 150, 40,  40),
        (350, 150, 40,  40),
        (550, 150, 40,  40),
        (150, 380, 40,  40),
        (350, 380, 40,  40),
        (550, 380, 40,  40),
        (350, 270, 40,  40),
    ],
]

# Artifact positions that change every 2 rounds
ARTIFACT_POSITIONS = [
    (400, 290),
    (650, 150),
    (200, 450),
    (600, 400),
    (100, 150),
    (700, 300),
]

# Keep a default for first round
WALLS       = ARENA_LAYOUTS[0]
ARTIFACT_POS = ARTIFACT_POSITIONS[0]
EXTRACTION_POS  = (680, 500)
EXTRACTION_SIZE = 50
