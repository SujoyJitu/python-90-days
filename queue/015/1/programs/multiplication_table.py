"""Multiplication table."""
def table(n): return [f"{n} x {i} = {n*i}" for i in range(1,11)]


if __name__ == "__main__":
    print(table(7))
