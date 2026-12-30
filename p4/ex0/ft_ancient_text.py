import sys


class InvalidInput(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)


def get_input() -> str:
    if (len(sys.argv) != 2):
        raise InvalidInput("Usage: ft_ancient_text.py <file>")
    return sys.argv[1]


def print_file(file_name: str) -> None:
    try:
        file = open(file_name)
        print("---")
        print(file.read())
        print("---")
        file.close()
        print(f"File '{file_name}' closed")
    except Exception as e:
        print(f"Error opening file '{file_name}': {e}")


if __name__ == "__main__":
    try:
        file_name = get_input()
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file `{file_name}`")
        print_file(file_name)
    except InvalidInput as e:
        print(f"{e}")
