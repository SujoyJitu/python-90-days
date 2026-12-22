"""Tokenizer."""
import re
def tokenize(s): return re.findall(r"[a-z0-9']+",s.lower())


if __name__ == "__main__":
    print(tokenize("Hello, AI world!"))
