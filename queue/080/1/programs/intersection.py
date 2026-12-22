"""Intersection."""
def common(a,b): return sorted(set(a)&set(b))


if __name__ == "__main__":
    print(common([1,2,3],[2,3,4]))
