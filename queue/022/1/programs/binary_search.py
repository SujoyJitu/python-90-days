"""Binary search."""
def search(a,x):
    lo,hi=0,len(a)-1
    while lo<=hi:
        m=(lo+hi)//2
        if a[m]==x: return m
        if a[m]<x: lo=m+1
        else: hi=m-1
    return -1


if __name__ == "__main__":
    print(search([1,3,5,7,9,11],7))
