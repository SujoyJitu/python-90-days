"""Linear search."""
def search(a,x):
    for i,v in enumerate(a):
        if v==x: return i
    return -1


if __name__ == "__main__":
    print(search([4,8,15],15))
