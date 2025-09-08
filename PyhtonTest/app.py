def add(a: int, b: int) -> int:
    """Return the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    x, y = 5, 7
    print(f"{x} + {y} = {add(x, y)}")
