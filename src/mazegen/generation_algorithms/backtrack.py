import random
from src.mazegen.models import Cell, MazeGenerator
from src.mazegen.maze_operations import (
        get_available,
        break_wall,
        check_done_gen
    )


def backtrack(
        maze: list[list[Cell]],
        stack: list[tuple[int, int]],
        gen: MazeGenerator) -> None:

    if gen.seed != 0:
        random.seed(gen.seed)
    else:
        random.seed()
    while True:
        if stack:
            x1, y1 = stack[0]
            maze[y1][x1].visited = True
            if check_done_gen(maze) is False:
                direction = get_available(x1, y1, gen.width, gen.height, maze)
                if direction and direction >= 0:
                    x2, y2 = break_wall(maze, y1, x1, direction)
                    stack.insert(0, (x2, y2))
                    continue
                else:
                    stack.pop(0)
                    continue
            return
