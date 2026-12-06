
def process_line(code: str, max_candidate_size: int|None = None) -> int:
    candidates = []
    max_candidate_size = max_candidate_size or len(code)
    for i in range(1, max_candidate_size + 1):
        candidates.append([set() for _ in range(i)])

    for i, c in enumerate(code):
        if c == '?':
            continue

        for candidate in candidates:
            position_in_candidate = i % len(candidate)
            candidate[position_in_candidate].add(c)
            pass

    # Find the longest candidate that has at most 1 option at each place
    for candidate in candidates:
        if not any([len(_) > 1 for _ in candidate]):
            # print(f'Found solution of size {len(candidate)}: {"".join(["".join(element) if len(element)>0 else "?" for element in candidate])}')
            return len(candidate)

    exit(f"No candidate found with max_candidate_size of {max_candidate_size}")

def problem1(filename: str) -> int:
    total = 0
    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            total += process_line(line)
    return total

def problem2(filename: str) -> int:
    with open(filename, "rt") as reader:
        entire_input = reader.readlines()

    as_one_line = "".join([item.strip() for item in entire_input])
    solution = process_line(as_one_line, max_candidate_size=2000)
    return solution

if __name__ == '__main__':
    filename_sample = "input_sample.txt"
    filename_sample_2 = "input_sample_2.txt"
    filename = "input.txt"

    #print(f"Answer to sample problem is {problem1(filename_sample)}")
    print(f"Answer to problem 1 is {problem1(filename)}")
    #print(f"Answer to sample problem for 2 is {problem2(filename_sample_2)}")
    print(f"Answer to problem 2 is {problem2(filename)}")
