#!/usr/bin/env python3
import sys
from src.output.output_maze import output_maze
from src.parsing import data_validator
from src.errors import ConfigError
from src.mazegen.models import MazeGenerator
from src.mazegen.maze_operations import ft_pattern
from src.mazegen.generation_algorithms.backtrack import backtrack


def main() -> None:
    if len(sys.argv) == 2:
        data: str = sys.argv[1]
        try:
            new_data = data_validator(data)
            if new_data is not None:
                maze = MazeGenerator(
                    new_data["WIDTH"],
                    new_data["HEIGHT"],
                    new_data["ENTRY"],
                    new_data["EXIT"],
                    new_data["OUTPUT_FILE"],
                    new_data["PERFECT"],
                    new_data["SEED"])

                grid = maze.gen_grid()
                ft_pattern(grid, new_data["WIDTH"], new_data["HEIGHT"])
                backtrack(grid, [(0, 0)], maze)
                output_maze(grid, maze)
                maze.gen_maze(grid)

                print(f"config: {new_data}")
        except ConfigError as error:
            print(f"[ErrorConfig] - {error}")
            sys.exit(1)
        except Exception as e:
            print(f"[Error] -{e}")
            sys.exit(1)

    else:
        print(
            "No config file provided, Usage: python3 a_maze_ing.py config.txt"
            )


if __name__ == "__main__":
    main()
