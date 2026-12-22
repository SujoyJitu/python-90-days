"""Max subarray."""
def max_sum(a):
    best=cur=a[0]
    for x in a[1:]:
        cur=max(x,cur+x); best=max(best,cur)
    return best


if __name__ == "__main__":
    print(max_sum([-2,1,-3,4,-1,2,1,-5,4]))
