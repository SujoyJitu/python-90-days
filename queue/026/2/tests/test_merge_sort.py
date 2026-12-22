import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from merge_sort import *

assert sort([38,27,43,3,9]) == [3, 9, 27, 38, 43]
print("merge sort: passed")
