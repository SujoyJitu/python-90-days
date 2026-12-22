"""Digit sum."""
def digit_sum(n): return sum(int(d) for d in str(abs(n)))


if __name__ == "__main__":
    print(digit_sum(9875))
