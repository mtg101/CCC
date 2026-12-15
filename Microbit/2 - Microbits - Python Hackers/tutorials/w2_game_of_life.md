# Week 2 · micro:bits: Python Hackers
## Big challenge: the Game of Life
MakeCode: https://makecode.microbit.org/

![A glider in the Game of Life: four steps of a five-square shape that ends up the same shape, one square down and to the right, so it crawls across the screen.](../ideas/game_of_life.png)

The screen is a grid of 16 squares across and 8 down. Each square is either alive or empty. Every step, each square counts how many of the 8 squares around it are alive:
- **Alive with 2 or 3 neighbours:** it stays alive.
- **Empty with exactly 3 neighbours:** a new one is born.
- **Anything else:** it's empty next time (too lonely, or too crowded).

That's all the rules there are, but watch what happens: shapes that wobble, shapes that crawl across the screen, and whole cities that grow and die. A mathematician called John Conway invented it in 1970. **A** starts again with a new random screen.

```python
W = 16
H = 8
cells: List[number] = []

def random_start():
    global cells
    cells = []
    for i in range(W * H):
        cells.append(randint(0, 1))

def neighbours(x: number, y: number):
    count = 0
    for dy in range(3):
        for dx in range(3):
            if dx != 1 or dy != 1:
                nx = (x + dx - 1 + W) % W
                ny = (y + dy - 1 + H) % H
                count += cells[ny * W + nx]
    return count

def next_step():
    global cells
    new_cells: List[number] = []
    for y in range(H):
        for x in range(W):
            n = neighbours(x, y)
            if n == 3 or (n == 2 and cells[y * W + x] == 1):
                new_cells.append(1)
            else:
                new_cells.append(0)
    cells = new_cells

def draw():
    OLED.clear()
    for y in range(H):
        for x in range(W):
            if cells[y * W + x] == 1:
                OLED.draw_filled_circle(x * 8 + 3, y * 8 + 3, 3)

def on_button_pressed_a():
    random_start()
input.on_button_pressed(Button.A, on_button_pressed_a)

OLED.init(128, 64)
random_start()

def on_forever():
    draw()
    next_step()
    basic.pause(200)
basic.forever(on_forever)
```

- All the squares live in one long list, `cells`: square (x, y) is at `y * W + x`. Each live square is drawn as a dot, 8 screen dots across.
- The `% W` makes the edges wrap round: a shape that crawls off the right comes back on the left.
- **Change it:** start with fewer squares alive (hint: `randint(0, 3)`, and only append 1 when it's 0). Does it last longer?
- **Change it:** make the rules different. What if a square is born with 3 **or 6** neighbours?
- **Draw your own start:** use your controller to move a cursor round the grid, and **A** to make a square alive, then press **B** to set it going.

---

Back to [Week 2's page](../week_2.md).
