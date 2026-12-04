from pathlib import Path

from PIL import Image


WIDTH = 18
HEIGHT = 17
FRAME_MS = 50

BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

OUTPUT = Path(
    "govee_h6840_progressive_yellow_star_scroll_down.gif"
)


def displayed_frame(tree):
    """Copy the tree state and apply the yellow star pixels."""
    pixels = [row.copy() for row in tree]

    # Strand 10 is x=9.
    # One-based rows 4–13 are y=3..12.
    for y in range(3, 13):
        if pixels[y][9] != BLACK:
            pixels[y][9] = YELLOW

    image = Image.new("RGB", (WIDTH, HEIGHT), BLACK)
    image.putdata([
        pixel
        for row in pixels
        for pixel in row
    ])
    return image


def generate_frames():
    tree = [
        [BLACK for _ in range(WIDTH)]
        for _ in range(HEIGHT)
    ]

    # Frame 1 is completely dark.
    frames = [displayed_frame(tree)]

    # Add one light per frame. Existing lights fall one row
    # when the position below is empty, filling each strand
    # upward from the bottom.
    for step in range(WIDTH * HEIGHT):
        for x in range(WIDTH):
            # Bottom-up iteration ensures each light moves
            # at most one row per frame.
            for y in range(HEIGHT - 2, -1, -1):
                if (
                    tree[y][x] != BLACK
                    and tree[y + 1][x] == BLACK
                ):
                    tree[y + 1][x] = tree[y][x]
                    tree[y][x] = BLACK

        # Introduce lights successively across the 18 strands.
        strand = step % WIDTH

        # Alternate red and green after every three complete
        # 18-LED rows.
        color = (
            RED
            if (step // (WIDTH * 3)) % 2 == 0
            else GREEN
        )

        tree[0][strand] = color
        frames.append(displayed_frame(tree))

    # Scroll the completed pattern downward. After 16 shifts,
    # the original top row is at the bottom. Looping then returns
    # to the initial dark frame.
    full_tree = [row.copy() for row in tree]

    for shift in range(1, HEIGHT):
        shifted = [
            [BLACK for _ in range(WIDTH)]
            for _ in range(HEIGHT)
        ]

        for y in range(shift, HEIGHT):
            shifted[y] = full_tree[y - shift].copy()

        frames.append(displayed_frame(shifted))

    assert len(frames) == 323
    return frames


def main():
    frames = generate_frames()

    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_MS,
        loop=0,
        disposal=2,
        optimize=False,
    )

    print(f"Created {OUTPUT} with {len(frames)} frames")


if __name__ == "__main__":
    main()
