"""Cosine similarity."""
def cosine(a,b):
    dot=sum(x*y for x,y in zip(a,b))
    return dot/(sum(x*x for x in a)**0.5*sum(y*y for y in b)**0.5)


if __name__ == "__main__":
    print(cosine([1,2,3],[2,4,6]))
