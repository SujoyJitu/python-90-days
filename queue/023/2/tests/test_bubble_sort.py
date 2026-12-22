import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from bubble_sort import *

assert sort([5,2,9,1]) == [1, 2, 5, 9]
print("bubble sort: passed")
