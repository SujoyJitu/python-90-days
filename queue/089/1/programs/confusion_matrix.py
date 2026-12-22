"""Confusion matrix."""
def confusion(t,p):
    m=[[0,0],[0,0]]
    for a,b in zip(t,p): m[a][b]+=1
    return m


if __name__ == "__main__":
    print(confusion([0,1,1,0],[0,1,0,0]))
