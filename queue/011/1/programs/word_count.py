"""Word count."""
from collections import Counter
def count_words(s): return dict(Counter(s.lower().split()))


if __name__ == "__main__":
    print(count_words("to be or not to be"))
