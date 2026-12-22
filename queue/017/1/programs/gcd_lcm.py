"""Gcd lcm."""
def gcd_lcm(a,b):
    x,y=a,b
    while y: x,y=y,x%y
    return x, a*b//x


if __name__ == "__main__":
    print(gcd_lcm(12,18))
