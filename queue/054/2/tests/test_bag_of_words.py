import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from bag_of_words import *

assert vectorize(["ai is fun","ai is useful"]) == (['ai', 'fun', 'is', 'useful'], [[1, 1, 1, 0], [1, 0, 1, 1]])
print("bag of words: passed")
