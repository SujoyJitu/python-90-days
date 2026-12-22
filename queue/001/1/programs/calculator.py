"""Calculator."""
def calc(a,b,op): return {"+":a+b,"-":a-b,"*":a*b,"/":a/b if b else None}[op]


if __name__ == "__main__":
    print(calc(6,3,"/"))
