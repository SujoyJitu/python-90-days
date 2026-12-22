"""Softmax."""
from math import exp
def softmax(a):
    e=[exp(x-max(a)) for x in a]
    return [v/sum(e) for v in e]


if __name__ == "__main__":
    print(softmax([1,2,3]))
