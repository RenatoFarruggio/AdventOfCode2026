from collections import Counter

def problem1(filename: str) -> int:
    items = []
    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            items.append(int(line))

    top_three_counts = Counter(items).most_common(3)
    prod = 1
    for (id, count) in top_three_counts:
        prod *= id
    return prod

def problem2(filename: str) -> int:
    items = []
    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            items.append(int(line))

    counts = Counter(items)

    # https://stackoverflow.com/a/20950686
    counts_sorted = sorted(counts.items(), key=lambda pair: pair[1])

    prod = 1
    for (key, _) in counts_sorted[:3]:
        prod *= key

    return prod

if __name__ == '__main__':
    filename_sample = "input_sample.txt"
    filename = "input.txt"

    #print(f"Answer to sample problem is {problem1(filename_sample)}")
    print(f"Answer to problem 1 is {problem1(filename)}")
    #print(f"Answer to sample problem for 2 is {problem2(filename_sample)}")
    print(f"Answer to problem 2 is {problem2(filename)}")
