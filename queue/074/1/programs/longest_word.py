"""Longest word."""
def longest(s): return max(s.split(),key=len)


if __name__ == "__main__":
    print(longest("machine learning is interesting"))
