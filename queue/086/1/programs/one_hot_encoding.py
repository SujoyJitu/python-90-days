"""One hot encoding."""
def one_hot(labels):
    c=sorted(set(labels))
    return [[int(x==y) for y in c] for x in labels]


if __name__ == "__main__":
    print(one_hot(["cat","dog","cat"]))
