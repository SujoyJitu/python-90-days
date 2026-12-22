"""Mean median mode."""
from statistics import mean,median,mode
def summary(a): return mean(a),median(a),mode(a)


if __name__ == "__main__":
    print(summary([2,3,3,5,7]))
