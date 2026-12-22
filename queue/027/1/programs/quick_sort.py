"""Quick sort."""
def sort(a):
    if len(a)<2: return a
    p,rest=a[0],a[1:]
    return sort([x for x in rest if x<p])+[p]+sort([x for x in rest if x>=p])


if __name__ == "__main__":
    print(sort([10,7,8,9,1,5]))
