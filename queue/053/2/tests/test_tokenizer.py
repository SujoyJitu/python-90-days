import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from tokenizer import *

assert tokenize("Hello, AI world!") == ['hello', 'ai', 'world']
print("tokenizer: passed")
