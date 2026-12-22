import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from one_hot_encoding import *

assert one_hot(["cat","dog","cat"]) == [[1, 0], [0, 1], [1, 0]]
print("one hot encoding: passed")
