"""Missing number."""
def missing(a,n): return n*(n+1)//2-sum(a)


if __name__ == "__main__":
    print(missing([1,2,4,5],5))
