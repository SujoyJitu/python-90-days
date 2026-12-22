import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from transpose import *

assert transpose([[1,2,3],[4,5,6]]) == [[1, 4], [2, 5], [3, 6]]
print("transpose: passed")
