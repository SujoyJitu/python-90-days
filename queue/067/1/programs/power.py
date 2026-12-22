"""Power."""
def power(b,e):
    r=1
    for _ in range(e): r*=b
    return r


if __name__ == "__main__":
    print(power(2,10))
