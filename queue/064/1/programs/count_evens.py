"""Count evens."""
def count_evens(a): return sum(x%2==0 for x in a)


if __name__ == "__main__":
    print(count_evens([1,2,3,4,6]))
