#!/usr/bin/python3

def input_temperature(temp_str: str) -> int:
    temp_int: int = int(temp_str)
    if temp_int < 0:
        raise Exception(f"{temp_int}°C is too cold for plants (min 0°C)")
    elif temp_int > 40:
        raise Exception(f"{temp_int}°C is too hot for plants (max 40°C)")
    else:
        return temp_int


def test_temperature() -> None:
    for temp in ("25", "abc", "100", "-50"):
        print(f"Input data is '{temp}'")
        try:
            value = input_temperature(temp)
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
        else:
            print(f"Temperature is now {value}°C")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    test_temperature()
