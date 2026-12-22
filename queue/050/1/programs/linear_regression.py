"""Linear regression."""
def fit(x,y):
    mx,my=sum(x)/len(x),sum(y)/len(y)
    m=sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x)
    return m, my-m*mx


if __name__ == "__main__":
    print(fit([1,2,3,4],[3,5,7,9]))
