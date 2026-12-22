"""Merge sort."""
def sort(a):
    if len(a)<2: return a
    m=len(a)//2
    l,r,out=sort(a[:m]),sort(a[m:]),[]
    while l and r: out.append(l.pop(0) if l[0]<=r[0] else r.pop(0))
    return out+l+r


if __name__ == "__main__":
    print(sort([38,27,43,3,9]))
