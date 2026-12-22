"""Remove duplicates."""
def unique(a): return list(dict.fromkeys(a))


if __name__ == "__main__":
    print(unique([1,2,2,3,1]))
