#!/usr/bin/python3

def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("abc")
        case 1:
            1 / 0
        case 2:
            open("missing.txt")
        case 3:
            "some str" + 42
        case _:
            return


def test_error_types() -> None:
    for i in range(5):
        try:
            print(f"Testing operation {i}...")
            garden_operations(i)
        except (ValueError, ZeroDivisionError, FileNotFoundError,
                TypeError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
