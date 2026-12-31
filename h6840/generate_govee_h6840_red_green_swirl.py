import math
from PIL import Image

WIDTH = 18       # Strands 1..18 (1-based)
HEIGHT = 17      # Bulbs 1..17 from bottom (1-based)
FRAMES = 36      # Smooth loop (2 frames per strand rotation)
DURATION_MS = 80

# Colors (RGB)
BG = (0, 0, 0)
RED = (255, 20, 20)
GREEN = (20, 255, 40)
STAR_GOLD = (255, 200, 40)
STAR_DIM = (90, 60, 10)

def circular_dist(a, b, mod=WIDTH):
    d = abs(a - b) % mod
    return min(d, mod - d)

frames = []

for f in range(FRAMES):
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    pixels = img.load()

    # Horizontal rotation offset across the 18 strands
    rot = (f / FRAMES) * WIDTH

    for bulb in range(1, HEIGHT + 1):       # 1-based from bottom
        row_idx = HEIGHT - bulb             # Convert to top-down image Y (0..16)

        # Taper width: narrow near the top cone apex, slightly wider at base
        max_dist = 0.45 if bulb >= 12 else 0.95

        # Steeper spiral pitch so front/back crossings are minimized
        twist = (bulb - 1) * 0.45

        red_center = (1 + rot + twist) % WIDTH
        green_center = (1 + rot + twist + WIDTH / 2.0) % WIDTH

        for strand in range(1, WIDTH + 1):  # 1-based strand
            col_idx = strand - 1

            # --- 1. Star topper override: strand 10, bulbs 4..13 ---
            if strand == 10 and 5 <= bulb <= 14:
                star_pos = bulb - 4  # 0 = bottom LED, 1..9 = counterclockwise
                active_led = f % 10
                if star_pos == active_led:
                    pixels[col_idx, row_idx] = (255, 255, 220)  # Bright tip
                elif (active_led - star_pos) % 10 <= 2:
                    pixels[col_idx, row_idx] = STAR_GOLD
                else:
                    pixels[col_idx, row_idx] = STAR_DIM
                continue

            # --- 2. Main tree swirls (red & green opposite) ---
            d_red = circular_dist(strand - 1, red_center, WIDTH)
            d_green = circular_dist(strand - 1, green_center, WIDTH)

            if d_red <= max_dist:
                pixels[col_idx, row_idx] = RED
            elif d_green <= max_dist:
                pixels[col_idx, row_idx] = GREEN
            else:
                pixels[col_idx, row_idx] = BG

    frames.append(img)

frames[0].save(
    "govee_h6840_red_green_swirl.gif",
    save_all=True,
    append_images=frames[1:],
    duration=DURATION_MS,
    loop=0,
    disposal=2,
)
print("Saved govee_h6840_red_green_swirl.gif")
