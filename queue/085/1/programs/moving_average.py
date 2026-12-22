"""Moving average."""
def moving_average(a,k): return [sum(a[i:i+k])/k for i in range(len(a)-k+1)]


if __name__ == "__main__":
    print(moving_average([1,2,3,4,5],3))
