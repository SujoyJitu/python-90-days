"""Bubble sort."""
def sort(a):
    a=a[:]
    for end in range(len(a)-1,0,-1):
        for i in range(end):
            if a[i]>a[i+1]: a[i],a[i+1]=a[i+1],a[i]
    return a


if __name__ == "__main__":
    print(sort([5,2,9,1]))
