"""Flatten list."""
def flatten(a): return [y for x in a for y in (flatten(x) if isinstance(x,list) else [x])]


if __name__ == "__main__":
    print(flatten([1,[2,[3,4]],5]))
