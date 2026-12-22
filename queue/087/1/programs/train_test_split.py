"""Train test split."""
def split(a,ratio=0.8):
    k=int(len(a)*ratio)
    return a[:k],a[k:]


if __name__ == "__main__":
    print(split(list(range(10))))
