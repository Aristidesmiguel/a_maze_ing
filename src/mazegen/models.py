from mlx import Mlx


COLORS = {"white": 0xFFFFFFFF}


class Cell():
    def __init__(self):
        self.walls = 0b1111
        self.visited = False
        self.visible = True
        self.blocked = False

    def close(self, pos: int) -> None:  # colocar 1
        self.walls |= pos

    def open(self, pos: int) -> None:  # colocar 0
        self.walls &= ~pos

    def closed(self, pos: int) -> None:
        return bool(self.walls & pos)


class Coordinates():
    def __init__(self):
        self.north = 0b0001
        self.east = 0b0010
        self.south = 0b0100
        self.west = 0b1000

    def opposite(self, coord: int) -> int:
        if coord == self.east:
            return self.west
        elif coord == self.south:
            return self.north
        elif coord == self.west:
            return self.east
        elif coord == self.north:
            return self.south


class MazeGenerator():
    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        output: str,
        perfect: bool,
        seed: int = 0
            ) -> None:

        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.perfect = perfect
        self.grid = self.gen_grid()
        self.seed = seed
        self.output = output

    def draw_line(
            self,
            x1: int,
            y1: int,
            x2: int,
            y2: int,
            color: str,
            Utils: tuple) -> None:

        mlx, mlx_ptr, win_ptr = Utils

        stepx = 1 if x2 >= x1 else -1
        for x in range(x1, x2 + stepx, stepx):
            mlx.mlx_pixel_put(mlx_ptr, win_ptr, x, y1, COLORS[color])

        stepy = 1 if y2 >= y1 else -1
        for y in range(y1, y2 + stepy, stepy):
            mlx.mlx_pixel_put(mlx_ptr, win_ptr, x1, y, COLORS[color])

    def draw_cell(
            self,
            x: int,
            y: int,
            size: int,
            color: str,
            Utils: tuple,
            cell: Cell) -> None:

        #  top
        if cell.closed(Coordinates().north) is True:
            self.draw_line(x, y, x + size, y, color, Utils)

        #  left
        if cell.closed(Coordinates().west) is True:
            self.draw_line(x, y, x, y + size, color, Utils)

        #  right
        if cell.closed(Coordinates().east) is True:
            self.draw_line(x + size, y, x + size, y + size, color, Utils)

        #  bottom
        if cell.closed(Coordinates().south) is True:
            self.draw_line(x, y + size, x + size, y + size, color, Utils)

    def gen_grid(self) -> list[list[int]]:
        base = []
        for y in range(0, self.height):
            row = []
            for x in range(0, self.width):
                row.append(Cell())
            base.append(row)
        return base

    def gen_maze(self, grid: list[list[int]]) -> None:
        y = 50
        size = 30
        mlx = Mlx()

        mlx_ptr = mlx.mlx_init()

        win_ptr = mlx.mlx_new_window(
            mlx_ptr,
            1920,
            1080,
            "A-Maze-Ing"
        )

        Utils = (mlx, mlx_ptr, win_ptr)

        for row in grid:
            x = 50
            for column in row:
                self.draw_cell(x, y, size, "white", Utils, column)
                x += size
            y += size

        def close_window(dummy):
            mlx.mlx_loop_exit(mlx_ptr)

        mlx.mlx_hook(win_ptr, 33, 0, close_window, None)
        mlx.mlx_loop(mlx_ptr)
