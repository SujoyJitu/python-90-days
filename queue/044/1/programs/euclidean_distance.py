"""Euclidean distance."""
def distance(a,b): return sum((x-y)**2 for x,y in zip(a,b))**0.5


if __name__ == "__main__":
    print(distance([0,0],[3,4]))
