
def problem1(filename: str) -> int:
    connections = {}

    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            #print(line)
            id, neighbors_string = line.split("-")
            id = int(id)
            neighbors = [int(item) for item in neighbors_string.split(",")]
            for neighbor in neighbors:
                if id in connections:
                    connections[id].add(neighbor)
                else:
                    connections[id] = {neighbor}

                if neighbor in connections:
                    connections[neighbor].add(id)
                else:
                    connections[neighbor] = {id}
            pass

    pass
    diagonal_ids = []
    current_id = None
    two_neighbors = set()
    for id in connections:
        if len(connections[id]) == 2:
            current_id = id
            diagonal_ids.append(current_id)
            two_neighbors = connections[current_id]
            break

    pass
    while two_neighbors != set():
        for id in connections:
            if id in diagonal_ids:
                continue

            if two_neighbors.difference(connections[id]) == set():
                current_id = id
                diagonal_ids.append(current_id)
                two_neighbors = connections[current_id].difference(two_neighbors)
                break

    pass
    middle_pos = len(diagonal_ids) // 2

    return diagonal_ids[middle_pos]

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
