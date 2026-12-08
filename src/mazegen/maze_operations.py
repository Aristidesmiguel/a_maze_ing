from src.mazegen.models import Cell, Coordinates
from random import choice


coords = Coordinates()


def check_integrity(maze: list[list[Cell]]) -> bool:
    for first_row in maze[0]:
        if first_row.closed(coords.north) is False:
            return False

    for last_row in maze[-1]:
        if last_row.closed(coords.south) is False:
            return False

    for boundaries in maze:
        if boundaries[0].closed(coords.west) is False:
            return False
        if boundaries[-1].closed(coords.east) is False:
            return False

    return True


def break_wall(
        maze: list[list[Cell]],
        y: int,
        x: int,
        direction: int) -> tuple[int, int] | None:

    if maze[y][x].closed:
        maze[y][x].open(direction)
        if check_integrity(maze) is False:
            maze[y][x].close(direction)
            return x, y
    if direction == coords.east:
        x += 1
    elif direction == coords.south:
        y += 1
    elif direction == coords.west:
        x -= 1
    elif direction == coords.north:
        y -= 1

    try:
        if x >= 0 and y >= 0:
            maze[y][x].open(coords.opposite(direction))
            if check_integrity(maze) is False:
                maze[y][x].close(coords.opposite(direction))
    except Exception:
        ...
    return x, y


def block_down(
        maze: list[list[Cell]],
        x: int,
        y: int,
        quantity: int) -> tuple[int, int]:

    for i in range(0, quantity):
        maze[y][x].blocked = True
        maze[y][x].visited = True
        y += 1
    return x, y - 1


def block_right(
        maze: list[list[Cell]],
        x: int,
        y: int,
        quantity: int) -> tuple[int, int]:

    for i in range(0, quantity):
        maze[y][x].blocked = True
        maze[y][x].visited = True
        x += 1
    return x - 1, y


def block_left(
        maze: list[list[Cell]],
        x: int,
        y: int,
        quantity: int) -> tuple[int, int]:

    for i in range(0, quantity):
        maze[y][x].blocked = True
        maze[y][x].visited = True
        x -= 1
    return x + 1, y


def ft_pattern(maze: list[list[Cell]], width: int, height: int) -> None:
    if width > 8 and height > 6:
        x = (width - 7) // 2
        y = (height - 5) // 2
        x, y = block_down(maze, x, y, 3)
        x, y = block_right(maze, x, y, 3)
        x, y = block_down(maze, x, y, 3)

        y -= 4
        x += 2
        x, y = block_right(maze, x, y, 3)
        x, y = block_down(maze, x, y, 3)
        x, y = block_left(maze, x, y, 3)
        x, y = block_down(maze, x, y, 3)
        x, y = block_right(maze, x, y, 3)


def get_available(
        x: int,
        y: int,
        width: int,
        height: int,
        grid: list[list[int]]) -> int:

    neighbors = []
    available = []
    if y - 1 >= 0:
        neighbors.append((x, y - 1, coords.north))
    if y + 1 < height:
        neighbors.append((x, y + 1, coords.south))
    if x - 1 >= 0:
        neighbors.append((x - 1, y, coords.west))
    if x + 1 < width:
        neighbors.append((x + 1, y, coords.east))
    for el in neighbors:
        x2, y2, direction = el
        if grid[y2][x2].visited is False:
            available.append(direction)
    if available:
        return choice(available)
    else:
        -1


def check_done_gen(maze: list[list[Cell]]) -> bool:
    for row in maze:
        for column in row:
            if column.visited is False:
                return False

    return True


""" def perfect_false(maze: list[list[Cell]]) -> None:
     """
