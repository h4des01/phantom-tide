WIDTH, HEIGHT = 800, 600
FPS = 60
TILE_SIZE = 40

# Colors
BLACK      = (0, 0, 0)
WHITE      = (255, 255, 255)
DARK_GRAY  = (30, 30, 30)
MID_GRAY   = (60, 60, 60)
RED        = (200, 40, 40)
GREEN      = (40, 200, 40)
GOLD       = (255, 200, 50)
BLUE       = (50, 100, 200)
ORANGE     = (255, 140, 0)
TEAL       = (0, 180, 160)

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