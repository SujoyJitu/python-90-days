import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from quick_sort import *

assert sort([10,7,8,9,1,5]) == [1, 5, 7, 8, 9, 10]
print("quick sort: passed")
