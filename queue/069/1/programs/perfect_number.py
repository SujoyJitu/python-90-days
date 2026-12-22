"""Perfect number."""
def is_perfect(n): return n>1 and sum(i for i in range(1,n) if n%i==0)==n


if __name__ == "__main__":
    print(is_perfect(28))
