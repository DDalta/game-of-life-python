import pygame
from presets import get_preset, save_preset

WIDTH = 600
HEIGHT = 600
CELL_SIZE = 10
G_ROWS = HEIGHT // CELL_SIZE
G_COLS = WIDTH // CELL_SIZE

UPDATE_INTERVAL = 250

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

def draw_grid(alive_cells: set) -> None:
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

def get_cell_from_mouse(mouse_position: tuple[int, int], alive_cells: set) -> None:
    x, y = mouse_position
    g_x = x // CELL_SIZE
    g_y = y // CELL_SIZE
    g_pos = (g_x, g_y)

    return g_pos

def get_neighbors(position: tuple[int, int]) -> list[tuple]:
    neighbors = set()

    x, y = position
    for i in range(-1, 2):
        dx = x + i
        if dx > G_COLS-1 or dx < 0: continue
        for j in range(-1, 2):
            dy = y + j
            if i == 0 and j == 0: continue
            if dy > G_ROWS-1 or dy < 0: continue
            neighbors.add((dx, dy))
    return neighbors

def update_cells(alive_cells: set) -> None:
    new_alive_cells = set()
    dead_cells = set()
    
    for cell in alive_cells:
        neighbors = get_neighbors(cell)

        alive_count = len(alive_cells.intersection(neighbors))
        if alive_count > 1 and alive_count < 4:
            new_alive_cells.add(cell)
        dead_cells.update(neighbors.difference(alive_cells))

    for cell in dead_cells:
        neighbors = get_neighbors(cell)

        if len(alive_cells.intersection(neighbors)) == 3:
            new_alive_cells.add(cell)

    return new_alive_cells

def main():
    running = True
    paused = True
    alive_cells: set = set()
    next_tick = UPDATE_INTERVAL
    selected_save = 0

    while running:

        pygame.display.set_caption("Paused" if paused else "Playing")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    g_pos = get_cell_from_mouse(event.pos, alive_cells)
                    if g_pos in alive_cells:
                        alive_cells.remove(g_pos)
                    else:    
                        alive_cells.add(g_pos)
                if event.button == 3:
                    paused = not paused
                    next_tick = pygame.time.get_ticks()
                    print(f"Paused: {paused}")

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e: # save alive cell positions to file
                    save_preset(alive_cells)
                elif event.key == pygame.K_r: # load alive cell positions from file
                    alive_cells = set(get_preset(selected_save))
                elif event.key == pygame.K_LEFT: # decrement current save selection
                    selected_save = max(0, selected_save-1)
                    print(f"{selected_save} selected")
                elif event.key == pygame.K_RIGHT: # increment current save selection
                    selected_save = min(selected_save+1, 100)
                    print(f"{selected_save} selected")

        ticks = pygame.time.get_ticks()
        if ticks > next_tick and not paused:
            next_tick += UPDATE_INTERVAL
            alive_cells = update_cells(alive_cells)

        screen.fill("darkslategrey")
        draw_grid(alive_cells)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()