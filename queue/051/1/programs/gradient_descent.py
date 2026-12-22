"""Gradient descent."""
def minimise(start,rate=0.1,steps=100):
    x=start
    for _ in range(steps): x-=rate*2*(x-3)
    return round(x,4)


if __name__ == "__main__":
    print(minimise(0))
