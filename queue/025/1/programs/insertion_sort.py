"""Insertion sort."""
def sort(a):
    out=[]
    for x in a:
        i=len(out)
        while i and out[i-1]>x: i-=1
        out.insert(i,x)
    return out


if __name__ == "__main__":
    print(sort([12,11,13,5,6]))
