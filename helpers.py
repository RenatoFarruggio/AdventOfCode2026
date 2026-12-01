

def transpose_list_of_lists(list_of_lists: list[list]) -> list[list]:
    """Returns the transposed list of lists.

    Example:
        >>> transpose_list_of_lists([[1,2,3], [4,5,6], [7,8,9]])
        [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    """
    # I took this answer from: https://stackoverflow.com/a/6473742

    transposed_list_of_lists = [list(i) for i in zip(*list_of_lists)]
    return transposed_list_of_lists


if __name__ == "__main__":
    print("Hello, helpers.py")
