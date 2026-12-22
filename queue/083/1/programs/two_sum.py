"""Two sum."""
def two_sum(a,t):
    seen={}
    for i,x in enumerate(a):
        if t-x in seen: return seen[t-x],i
        seen[x]=i


if __name__ == "__main__":
    print(two_sum([2,7,11,15],9))
