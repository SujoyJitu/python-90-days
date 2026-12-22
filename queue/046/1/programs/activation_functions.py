"""Activation functions."""
from math import exp
def sigmoid(x): return 1/(1+exp(-x))
def relu(x): return max(0,x)


if __name__ == "__main__":
    print((sigmoid(0),relu(-3)))
