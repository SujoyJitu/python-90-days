"""Grade."""
def grade(m): return "A" if m>=80 else "B" if m>=65 else "C" if m>=50 else "F"


if __name__ == "__main__":
    print(grade(72))
