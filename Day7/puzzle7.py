
def problem1(filename: str) -> str:
    instructions = dict()
    coordinates = dict()
    START_LABEL = "SHOVEL"

    def calculate_and_save_coordinates(label: str) -> None:
        if label in coordinates:
            return

        instruction = instructions[label] # Fails if label not in instruction - cannot be the case
        if "at " in instruction:
            # A is at 10606,-13707
            x, y = instruction[3:].split(",")
        elif " from " in instruction:
            # B is +17,-161 from A
            coordinate_string, point_from = instruction.split(" from ")

            calculate_and_save_coordinates(point_from)
            other_point_x, other_point_y = coordinates[point_from]

            offset_x, offset_y = coordinate_string.split(",")
            offset_x, offset_y = int(offset_x), int(offset_y)

            x = other_point_x + offset_x
            y = other_point_y + offset_y
        elif "between " in instruction:
            # START_LABEL is between F and C
            point_a, point_b = instruction.split("between ")[1].split(" and ")

            calculate_and_save_coordinates(point_a)
            calculate_and_save_coordinates(point_b)

            point_a_x, point_a_y = coordinates[point_a]
            point_b_x, point_b_y = coordinates[point_b]

            x = (point_a_x + point_b_x) / 2
            y = (point_a_y + point_b_y) / 2
        else:
            exit(f'Instruction "{instruction}" cannot be parsed!')

        coordinates[label] = int(x), int(y)

    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            label, instruction = line.split(" is ")
            instructions[label] = instruction

    calculate_and_save_coordinates(START_LABEL)
    shovel_coordinates = coordinates[START_LABEL]
    return f"{shovel_coordinates[0]},{shovel_coordinates[1]}"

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
