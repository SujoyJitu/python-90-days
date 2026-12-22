"""Character frequency."""
from collections import Counter
def frequency(s): return dict(Counter(s))


if __name__ == "__main__":
    print(frequency("banana"))
