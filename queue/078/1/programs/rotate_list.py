"""Rotate list."""
def rotate(a,k): return a[-k%len(a):]+a[:-k%len(a)] if a else a


if __name__ == "__main__":
    print(rotate([1,2,3,4,5],2))
