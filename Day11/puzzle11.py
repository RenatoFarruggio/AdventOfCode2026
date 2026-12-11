
def problem1(filename: str) -> int:
    acc = 2026
    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            #print(line)
            _, rhs = line.split(" = ")

            if " if " in rhs:
                operation, condition = rhs.split(" if ")
                # if condition not met
                if " < " in condition:
                    if not acc < int(condition.split("<")[1]):
                        continue
                elif " > " in condition:
                    if not acc > int(condition.split(">")[1]):
                        continue
                else:
                    assert False

            else:
                operation = rhs

            if " + " in operation:
                value = int(operation.split(" + ")[1])
                acc = acc + value
            elif " - " in operation:
                value = int(operation.split(" - ")[0])
                acc = value - acc
            else:
                assert False

            #print(f"   {acc=}")

    return acc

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
