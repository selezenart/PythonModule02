#!/usr/bin/python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    for _ in range(2):
        temp = input("Enter temperature: ")
        print(f"Input data is '{temp}'")
        try:
            value = input_temperature(temp)
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
        else:
            print(f"Temperature is now {value}°C")
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
