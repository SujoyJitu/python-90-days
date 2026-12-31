"""Vowel count."""
def vowels(s): return sum(c in "aeiou" for c in s.lower())


if __name__ == "__main__":
    print(vowels("Artificial Intelligence"))
