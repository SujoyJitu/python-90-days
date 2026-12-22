import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from longest_word import *

assert longest("machine learning is interesting") == 'interesting'
print("longest word: passed")
