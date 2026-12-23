def add(first: int | float, second: int | float) -> int | float:
    """Return the sum of two numbers."""
    if type(first) not in (int, float) or type(second) not in (int, float):
        raise TypeError("Both arguments must be integers or floats.")
    return first + second


if __name__ == "__main__":
    print(add(3, 4))
