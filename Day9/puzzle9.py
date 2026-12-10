
class Board:
    height : int
    width : int

    grid_original : list[list[str]]
    grid : list[list[str]]

    def __init__(self, original_input: list[str]):
        self.height = len(original_input)
        self.width = len(original_input[0].strip())

        self.grid_original = [list(c) for c in [line.strip() for line in original_input]]
        self.grid = [list(c) for c in [line.strip() for line in original_input]]


        pass

    def _is_free_top(self, x: int, y: int) -> bool|None:
        # Ignorant of the current grid status at (x, y)
        # Returns
        #  - None if neighboring grid cell is '.'
        #  - False if neighboring grid cell is, for example, '#'

        # Check if border
        if x <= 0:
            return False

        neighbor_character = self.grid[x-1][y]
        match neighbor_character:
            case '.':
                return None
            case '#' | 'L' | '-' | 'J':
                return False
            case '7' | '|' | 'F':
                return True
            case _:
                exit(f"Unknown character {neighbor_character} at {x=} {y=}!")

    def _is_free_bottom(self, x: int, y: int) -> bool | None:
        # Ignorant of the current grid status at (x, y)
        # Returns
        #  - None if neighboring grid cell is '.'
        #  - False if neighboring grid cell is, for example, '#'

        # Check if border
        if x >= self.height - 1:
            return False

        neighbor_character = self.grid[x + 1][y]
        match neighbor_character:
            case '.':
                return None
            case '#' | '7' | '-' | 'F':
                return False
            case 'L' | '|' | 'J':
                return True
            case _:
                exit(f"Unknown character {neighbor_character} at {x=} {y=}!")

    def _is_free_left(self, x: int, y: int) -> bool | None:
        # Ignorant of the current grid status at (x, y)
        # Returns
        #  - None if neighboring grid cell is '.'
        #  - False if neighboring grid cell is, for example, '#'

        # Check if border
        if y <= 0:
            return False

        neighbor_character = self.grid[x][y - 1]
        match neighbor_character:
            case '.':
                return None
            case '#' | 'J' | '|' | '7':
                return False
            case 'F' | '-' | 'L':
                return True
            case _:
                exit(f"Unknown character {neighbor_character} at {x=} {y=}!")

    def _is_free_right(self, x: int, y: int) -> bool | None:
        # Ignorant of the current grid status at (x, y)
        # Returns
        #  - None if neighboring grid cell is '.'
        #  - False if neighboring grid cell is, for example, '#'

        # Check if border
        if y >= self.width - 1:
            return False

        neighbor_character = self.grid[x][y + 1]
        match neighbor_character:
            case '.':
                return None
            case '#' | 'F' | '|' | 'L':
                return False
            case '7' | '-' | 'J':
                return True
            case _:
                exit(f"Unknown character {neighbor_character} at {x=} {y=}!")

    def print_grid(self) -> None:
        for line in self.grid:
            print("".join(line))

    def solve_board_simple(self) -> None:

        changed = True
        while changed:
            changed = False
            for x in range(self.height):
                for y in range(self.width):
                    if self.grid[x][y] != '.':
                        continue

                    free_top = self._is_free_top(x, y)
                    free_bottom = self._is_free_bottom(x, y)
                    free_left = self._is_free_left(x, y)
                    free_right = self._is_free_right(x, y)
                    frees = [free_top, free_bottom, free_left, free_right]
                    num_fixed_true = len([_ for _ in frees if _ == True])
                    num_fixed_false = len([_ for _ in frees if _ == False])

                    if num_fixed_true < 2 and num_fixed_false < 2:
                        continue

                    assert num_fixed_false < 3
                    assert num_fixed_true < 3

                    possibilities = {'|', '-', 'F', '7', 'L', 'J'}

                    if num_fixed_false >= 2:
                        if free_top == False:
                            possibilities.discard('|')
                            possibilities.discard('L')
                            possibilities.discard('J')
                        if free_bottom == False:
                            possibilities.discard('|')
                            possibilities.discard('F')
                            possibilities.discard('7')
                        if free_left == False:
                            possibilities.discard('-')
                            possibilities.discard('7')
                            possibilities.discard('J')
                        if free_right == False:
                            possibilities.discard('-')
                            possibilities.discard('F')
                            possibilities.discard('L')

                        assert len(possibilities) == 1
                        self.grid[x][y] = possibilities.pop()
                        changed = True

                    elif num_fixed_true >= 2:
                        if free_top:
                            possibilities.discard('-')
                            possibilities.discard('F')
                            possibilities.discard('7')
                        if free_bottom:
                            possibilities.discard('-')
                            possibilities.discard('L')
                            possibilities.discard('J')
                        if free_left:
                            possibilities.discard('|')
                            possibilities.discard('F')
                            possibilities.discard('L')
                        if free_right:
                            possibilities.discard('|')
                            possibilities.discard('7')
                            possibilities.discard('J')

                        assert len(possibilities) == 1
                        self.grid[x][y] = possibilities.pop()
                        changed = True

        #self.print_grid()

    def get_price_to_print(self) -> int:
        # | takes 2 microseconds to print.
        # - takes 3 microseconds to print.
        # F takes 5 microseconds to print.
        # 7 takes 7 microseconds to print.
        # L takes 11 microseconds to print.
        # J takes 13 microseconds to print.
        #
        # However, these are only the base print times; to find the actual print time of a tile, you need to multiply
        # the base print time by the tile's position factor. The position factor starts at 1;
        # it goes up by 1 for each tile between this tile and the top edge of the board,and
        # it goes up by 1000 for each tile between this tile and the left edge of the board.
        #
        # 0001 1001 2001 ...
        # 0002 1002 2002 ...
        # 0003 1003 2003 ...
        #  ...  ...  ... ...
        cost_by_char = {
            '|': 2,
            '-': 3,
            'F': 5,
            '7': 7,
            'L': 11,
            'J': 13
        }
        price = 0
        for x in range(self.height):
            for y in range(self.width):
                price += cost_by_char.get(self.grid[x][y], 0) * (1 + x + 1000 * y)
        return price


def problem1(filename: str) -> int:
    board = None

    with open(filename, "rt") as reader:
        original_input = reader.readlines()
        board = Board(original_input)

    board.solve_board_simple()

    price_to_print = board.get_price_to_print()

    return price_to_print

def problem2(filename: str) -> int:
    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            print(line)
    return 999

if __name__ == '__main__':
    filename_sample = "input_sample.txt"
    filename = "input.txt"

    #print(f"Answer to sample problem is {problem1(filename_sample)}")
    print(f"Answer to problem 1 is {problem1(filename)}")
    #print(f"Answer to sample problem for 2 is {problem2(filename_sample)}")
    #print(f"Answer to problem 2 is {problem2(filename)}")
