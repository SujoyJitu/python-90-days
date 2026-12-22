"""Transpose."""
def transpose(m): return [list(c) for c in zip(*m)]


if __name__ == "__main__":
    print(transpose([[1,2,3],[4,5,6]]))
