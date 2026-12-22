"""Square root."""
def sqrt(n):
    x=n or 1
    for _ in range(30): x=(x+n/x)/2
    return round(x,6) if n else 0


if __name__ == "__main__":
    print(sqrt(49))
