"""Armstrong."""
def is_armstrong(n): return n==sum(int(d)**len(str(n)) for d in str(n))


if __name__ == "__main__":
    print(is_armstrong(153))
