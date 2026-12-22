"""Acronym."""
def acronym(s): return "".join(w[0].upper() for w in s.split())


if __name__ == "__main__":
    print(acronym("artificial intelligence"))
