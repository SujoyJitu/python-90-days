import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from insertion_sort import *

assert sort([12,11,13,5,6]) == [5, 6, 11, 12, 13]
print("insertion sort: passed")
