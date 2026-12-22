"""Stop words."""
def clean(s): return [w for w in s.lower().split() if w not in {"a","an","the","is","of"}]


if __name__ == "__main__":
    print(clean("The future of AI is bright"))
