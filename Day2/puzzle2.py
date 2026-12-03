
mappings = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def problem1(filename: str) -> int:
    global mappings

    def process_line(line: str) -> int:
        mod = len(mappings)

        total_distance = 0
        current_position = 0
        for char in line:
            value = mappings[char]
            if value > current_position:
                total_distance += (value - current_position)
                current_position = value
            else:
                total_distance += (value - current_position + mod)
                current_position = value

        return total_distance

    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            total_dist = process_line(line)
            #print(f"A robot with program '{line}' would travel a total distance of {total_dist}.")
    return total_dist

def problem2(filename: str) -> int:
    # Assuming that all 6 colors appear at least once, the solution is rather straight forward:
    # We order all r to the start (count(r) * 6)
    # Then, we go backwards (in colors), i.e. when all r's are used, we go to v. (count(v) * 6 - 1). Then -1 comes from
    # the first operation, going from r to v, which takes 5 instead of 6 steps.
    # We repeat this for all colors, and end up with:
    #  Max steps = count(r) * 6
    #            + count(v) * 6 - 1
    #            + count(b) * 6 - 1
    #            + count(g) * 6 - 1
    #            + count(y) * 6 - 1
    #            + count(o) * 6 - 1
    # which can be simplified (still under the assumption that all colors appear at least once):
    #  Max steps = len(input_string) * 6 - 5
    #
    # I think the assumption can be relaxed to assuming that o (the second color) appears. If it doesn't, we subtract 4
    # instead of 5. If the third color (y) doesn't appear either, we subtract 3 instead, and so on.

    max_steps = 0
    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            if 'r' not in line:
                raise NotImplementedError("We didn't expect an input line that doesn't contain an 'r'.")
            subtrahend = 5
            if 'o' in line:
                subtrahend = 5
            elif 'y' in line:
                subtrahend = 4
            elif 'g' in line:
                subtrahend = 3
            elif 'b' in line:
                subtrahend = 2
            elif 'v' in line:
                subtrahend = 1
            max_steps = len(line) * 6 - subtrahend
    return max_steps

if __name__ == '__main__':
    filename_sample = "input_sample_1.txt"
    filename = "input.txt"

    #print(f"Answer to sample problem is {problem1(filename_sample)}")
    print(f"Answer to problem 1 is {problem1(filename)}")
    #print(f"Answer to sample problem for 2 is {problem2(filename_sample)}")
    print(f"Answer to problem 2 is {problem2(filename)}")
