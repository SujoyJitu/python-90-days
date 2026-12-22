"""Mean squared error."""
def mse(t,p): return sum((a-b)**2 for a,b in zip(t,p))/len(t)


if __name__ == "__main__":
    print(mse([1,2,3],[1,2,5]))
