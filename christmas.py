# Christmas show for the BBC micro:bit (MicroPython, works on V1 and V2)
# 1. Twinkling stars  2. Snowfall that piles up  3. "HYVAA JOULUA" text
from microbit import display, Image, sleep
import random

FRAME = 60  # ms per animation frame


def show(grid):
    """Show a 5x5 list of brightness values (0-9)."""
    display.show(Image(":".join("".join(str(v) for v in row) for row in grid)))


def fade_out(grid, steps=6, delay=80):
    for s in range(steps, -1, -1):
        show([[v * s // steps for v in row] for row in grid])
        sleep(delay)


def stars(duration=5000):
    bright = [[0] * 5 for _ in range(5)]
    direction = [[0] * 5 for _ in range(5)]  # +1 = brightening, -1 = dimming
    t = 0
    while t < duration:
        # start a new star now and then
        if random.randint(0, 2) == 0:
            x, y = random.randint(0, 4), random.randint(0, 4)
            if direction[y][x] == 0:
                direction[y][x] = 1
        for y in range(5):
            for x in range(5):
                if direction[y][x]:
                    bright[y][x] += 3 * direction[y][x]
                    if bright[y][x] >= 9:
                        bright[y][x], direction[y][x] = 9, -1
                    elif bright[y][x] <= 0:
                        bright[y][x], direction[y][x] = 0, 0
        show(bright)
        sleep(FRAME)
        t += FRAME
    fade_out(bright)


def snowfall(max_time=15000):
    pile = [0] * 5      # snow height in each column
    flakes = []         # falling flakes as [x, y]
    t = 0
    tick = 0
    while t < max_time and min(pile) < 2:
        tick += 1
        # flakes move every 3rd frame so they drift down gently
        if tick % 3 == 0:
            for f in flakes[:]:
                if f[1] + 1 >= 5 - pile[f[0]]:
                    pile[f[0]] += 1          # landed on the snow pile
                    flakes.remove(f)
                else:
                    f[1] += 1
                    # small sideways wobble
                    if random.randint(0, 3) == 0:
                        nx = f[0] + random.choice((-1, 1))
                        if 0 <= nx <= 4 and f[1] < 5 - pile[nx]:
                            f[0] = nx
            if random.randint(0, 1) == 0:
                x = random.randint(0, 4)
                if pile[x] < 4:
                    flakes.append([x, 0])

        grid = [[0] * 5 for _ in range(5)]
        for x in range(5):
            for h in range(pile[x]):
                grid[4 - h][x] = 4               # settled snow is dimmer
        for x, y in flakes:
            grid[y][x] = 9                       # falling flakes are bright
        show(grid)
        sleep(FRAME)
        t += FRAME

    sleep(800)
    fade_out(grid, delay=150)                    # snow melts away


def greeting():
    display.scroll("HYVAA JOULUA", delay=110)
    # sparkle burst to finish
    for _ in range(3):
        display.show(Image("90909:09990:99999:09990:90909"))
        sleep(200)
        display.show(Image("00000:09090:00900:09090:00000"))
        sleep(200)
    display.clear()
    sleep(500)


while True:
    stars()
    snowfall()
    greeting()
