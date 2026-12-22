"""Second largest."""
def second(a): return sorted(set(a))[-2]


if __name__ == "__main__":
    print(second([10,5,20,8]))
