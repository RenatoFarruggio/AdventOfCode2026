
def problem1(filename: str) -> str:
    seed = ""
    password_start = 0
    password_length = 0

    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            if "Seed" in line:
                seed = line.split(": ")[1]
            if "Password start" in line:
                password_start = int(line.split(": ")[1])
            if "Password length" in line:
                password_length = int(line.split(": ")[1])

    pass
    full_string = seed
    substring_start = 0
    substring_length = 1
    while len(full_string) < password_start + password_length:
        string_to_append = full_string[substring_start:substring_start+substring_length]
        full_string += string_to_append[::-1]
        substring_start += 1
        substring_length += 1
    return full_string[password_start-1:password_start+password_length-1]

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
