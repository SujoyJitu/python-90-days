"""Matrix multiply."""
def multiply(a,b): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]


if __name__ == "__main__":
    print(multiply([[1,2],[3,4]],[[5,6],[7,8]]))
