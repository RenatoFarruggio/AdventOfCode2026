from itertools import product

class FancyMicrowave:
    def __init__(self):
        self.current_value = 0

    def get_current_value(self) -> int:
        return self.current_value

    # [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A
    # instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a
    # second time would change the value to 33.
    def _append(self, value: int) -> None:
        if self.current_value == 0:
            self.current_value = value
        else:
            self.current_value = int(str(self.current_value) + str(value))

    # [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once
    # would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
    def _multiply(self, value: int) -> None:
        self.current_value *= value

    # [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118,
    # pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
    def _divide(self, value: int) -> None:
        self.current_value = int(self.current_value / value)

    # [A->B]: When pressed, replaces all instances of A in the displayed value with B.
    # If the screen currently shows 101, pushing [1->8] would change the value to 808.
    # If the screen currently shows 0, pushing [0->8] would change the value to 8.
    def _replace(self, value_from: int, value_to: int) -> None:
        str_current_value = str(self.current_value)
        str_current_value = str_current_value.replace(str(value_from), str(value_to))
        self.current_value = int(str_current_value)

    # [oct]: When pressed, replaces the displayed value with the digits of its octal representation.
    # If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would
    # change the value to 255.
    def _octal(self) -> None:
        self.current_value = int(oct(self.current_value)[2:])

    # [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one
    # digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2;
    # pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
    def _remove_last(self) -> None:
        self._divide(10)

    def operation_from_string(self, input_command, prevent_exceeding_four_digits = False):
        """ Applies operation from string by calling the appropriate function """
        original_current_value = self.current_value
        operation = input_command[1:-1]
        if operation == "oct":
            self._octal()
        elif operation == "bksp":
            self._remove_last()
        elif operation[0] == "*":
            self._multiply(int(operation[1:]))
        elif operation[0] == '/':
            self._divide(int(operation[1:]))
        elif '->' in operation:
            self._replace(int(operation[0]), int(operation[3]))
        else:
            try:
                self._append(int(operation))
            except (ValueError, TypeError):
                exit(f"Unknown command: {input_command}")

        if prevent_exceeding_four_digits and self.current_value > 9999:
            self.current_value = original_current_value

def problem1(filename: str) -> int:
    possible_commands = []
    solutions = {}

    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            #print(f"line: {line}")
            #print("")
            possible_commands = line.split(" ")

    combinations = list(product(possible_commands, repeat=1))
    for repeats in [2, 3]:
        combinations += product(possible_commands, repeat=repeats)

    for combination in combinations:
        # Debugging tool
        #if combination == ('[9]', '[*9]', '[1->9]'):
        #    pass
        fancy_microwave = FancyMicrowave()
        for operation in combination:
            fancy_microwave.operation_from_string(operation)
        current_solution = fancy_microwave.get_current_value()

        solutions[current_solution] = " ".join(list(combination))

    solutions[0] = "(no buttons pressed)"
    sorted_solutions = dict(sorted(solutions.items()))
    #for solution_key, solution_value in list(sorted_solutions.items()):
    #    print(f"{solution_key}: {solution_value}")

    return sum(solutions.keys())

def problem2(filename: str) -> int:
    possible_commands = []
    solutions = [False] * 10000
    max_button_presses = 20

    with open(filename, "rt") as reader:
        while line := reader.readline():
            line = line.rstrip()
            possible_commands = line.split(" ")

    for repeats in range(2, max_button_presses):
        #from tictoc import tic,toc
        #tic()
        combinations = list(product(possible_commands, repeat=repeats))
        print(f"Calculate solutions of {repeats} steps: {len(list(combinations))} combinations")

        for combination in combinations:
            # Debugging tool
            # if combination == ('[9]', '[*9]', '[1->9]'):
            #    pass
            fancy_microwave = FancyMicrowave()
            for operation in combination:
                fancy_microwave.operation_from_string(operation, prevent_exceeding_four_digits=True)
            current_solution = fancy_microwave.get_current_value()

            solutions[current_solution] = True

        # Print current result
        overall_sum = 0
        for i, val in enumerate(solutions):
            if val:
                overall_sum += i
        print(f"Current sum is: {overall_sum}")
        #toc()
        print("")

    # Evaluate
    overall_sum = 0
    for i, val in enumerate(solutions):
        if val:
            overall_sum += i
    return overall_sum

if __name__ == '__main__':
    filename_sample = "input_sample.txt"
    filename = "input.txt"

    #print(f"Answer to sample problem is {problem1(filename_sample)}")
    #print(f"Answer to problem 1 is {problem1(filename)}")
    print(f"Answer to sample problem for 2 is {problem2(filename_sample)}")
    #print(f"Answer to problem 2 is {problem2(filename)}")
