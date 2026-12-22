"""Bag of words."""
def vectorize(docs):
    vocab=sorted({w for d in docs for w in d.split()})
    return vocab,[[d.split().count(w) for w in vocab] for d in docs]


if __name__ == "__main__":
    print(vectorize(["ai is fun","ai is useful"]))
