"""Caesar cipher."""
def encrypt(s,k):
    out=""
    for c in s:
        if c.isascii() and c.isalpha():
            base=ord("A" if c.isupper() else "a")
            c=chr((ord(c)-base+k)%26+base)
        out+=c
    return out


if __name__ == "__main__":
    print(encrypt("Hello",3))
