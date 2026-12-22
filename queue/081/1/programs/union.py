"""Union."""
def union(a,b): return sorted(set(a)|set(b))


if __name__ == "__main__":
    print(union([1,2],[2,3]))
