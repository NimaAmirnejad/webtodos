import os

FILEPATH = os.path.join(os.path.dirname(__file__), "todos.txt")


def get_todos(filepath=None):
    """Read a text file and return the list of
    todo items.
    """
    if filepath is None:
        filepath = FILEPATH
    with open(filepath, 'r') as file:
        todos = file.readlines()
    return todos

def write_todos(todos_arg="", filepath=None):
    if filepath is None:
        filepath = FILEPATH
    with open(filepath, "w") as file:
        file.writelines(todos_arg)

if __name__ == "__main__":
    print("Hello")
    print(get_todos())
    #prin
 