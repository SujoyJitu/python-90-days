"""Matrix add."""
def add(a,b): return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]


if __name__ == "__main__":
    print(add([[1,2],[3,4]],[[5,6],[7,8]]))
