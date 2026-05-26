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
WALLS = [
    (0,   0,   800, 20),   # top
    (0,   580, 800, 20),   # bottom
    (0,   0,   20,  600),  # left
    (780, 0,   20,  600),  # right
    (150, 100, 20,  200),  # inner wall 1
    (300, 300, 200, 20),   # inner wall 2
    (550, 100, 20,  250),  # inner wall 3
    (150, 420, 300, 20),   # inner wall 4
]

# Artifact & extraction
ARTIFACT_POS    = (400, 290)
EXTRACTION_POS  = (680, 500)
EXTRACTION_SIZE = 50