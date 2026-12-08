from src.mazegen.models import Cell, MazeGenerator


def output_maze(maze: list[list[Cell]], gen: MazeGenerator) -> bool:
    hexadecimal = ""
    for row in maze:
        substring = ""
        for column in row:
            substring += f"{column.walls:x}"
        hexadecimal += f"{substring}\n"

    hexadecimal += f"\n{gen.entry[0]}, {gen.entry[1]}        # entry (x, y)\n"
    hexadecimal += f"{gen.exit[0]}, {gen.exit[1]}        # exit (x, y)"

    with open(gen.output, "w") as file:
        file.write(hexadecimal)

    print(hexadecimal)
