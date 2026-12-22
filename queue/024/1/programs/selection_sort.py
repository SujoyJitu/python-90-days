"""Selection sort."""
def sort(a):
    a=a[:]
    for i in range(len(a)):
        j=min(range(i,len(a)),key=a.__getitem__)
        a[i],a[j]=a[j],a[i]
    return a


if __name__ == "__main__":
    print(sort([64,25,12,22]))
