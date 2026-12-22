"""Remove spaces."""
def remove_spaces(s): return "".join(s.split())


if __name__ == "__main__":
    print(remove_spaces("a b  c"))
