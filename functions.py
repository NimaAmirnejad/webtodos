import os

FILEPATH = os.path.join(os.path.dirname(__file__), "todos.txt")


def get_todos(filepath=None):
    """Read the todo file and return the list of todo items.

    Creates an empty file first if it does not exist yet, so the app
    works on a fresh clone without a checked-in data file.
    """
    if filepath is None:
        filepath = FILEPATH
    if not os.path.exists(filepath):
        write_todos([], filepath)
        return []
    with open(filepath, "r") as file:
        todos = file.readlines()
    return todos


def write_todos(todos_arg="", filepath=None):
    if filepath is None:
        filepath = FILEPATH
    with open(filepath, "w") as file:
        file.writelines(todos_arg)


if __name__ == "__main__":
    print(get_todos())
