"""Binary converter."""
def to_binary(n):
    out=""
    while n:
        out=str(n%2)+out; n//=2
    return out or "0"


if __name__ == "__main__":
    print(to_binary(42))
