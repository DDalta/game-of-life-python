import pygame

WIDTH = 600
HEIGHT = 600
CELL_SIZE = 25
G_ROWS = HEIGHT // CELL_SIZE
G_COLS = WIDTH // CELL_SIZE

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

alive_cells: tuple[int, int] = {(1, 3), (5, 6), (4, 5), (10, 11)}

def draw_grid() -> None:
    for row in range(CELL_SIZE, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, "dimgrey", (0, row), (WIDTH, row), 1)

    for col in range(CELL_SIZE, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, "dimgrey", (col, 0), (col, HEIGHT), 1)

    for cell in alive_cells:
        g_x, g_y = cell
        x = g_x * CELL_SIZE
        y = g_y * CELL_SIZE
        rect = pygame.Rect(x+1, y+1, CELL_SIZE-1, CELL_SIZE-1)
        pygame.draw.rect(screen, "gold",  rect)

def toggle_cell(mouse_position: tuple[int, int]) -> None:
    x, y = mouse_position
    g_x = x // CELL_SIZE
    g_y = y // CELL_SIZE
    g_pos = (g_x, g_y)

    if g_pos in alive_cells:
        alive_cells.remove(g_pos)
        return
    alive_cells.add(g_pos)

def update_cells() -> None:
    pass

def get_neighbors(position: tuple[int, int]) -> list[tuple]:
    neighbors = []

    x, y = position
    for i in range(-1, 2):
        dx = x + i
        if dx > 40 and dx < 0: continue
        for j in range(-1, 2):
            dy = y + j
            if i == 0 and j == 0: continue
            if dy > 40 and dy < 0: continue
            neighbors.append((dx, dy))
    return neighbors

def main():
    running = True
    paused = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    toggle_cell(event.pos)

        screen.fill("darkslategrey")
        draw_grid()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()