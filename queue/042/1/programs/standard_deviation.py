"""Standard deviation."""
def std(a):
    m=sum(a)/len(a)
    return (sum((x-m)**2 for x in a)/len(a))**0.5


if __name__ == "__main__":
    print(std([2,4,4,4,5,5,7,9]))
