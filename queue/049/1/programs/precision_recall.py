"""Precision recall."""
def precision_recall(t,p):
    tp=sum(a and b for a,b in zip(t,p))
    return tp/max(sum(p),1), tp/max(sum(t),1)


if __name__ == "__main__":
    print(precision_recall([1,0,1,1],[1,1,0,1]))
