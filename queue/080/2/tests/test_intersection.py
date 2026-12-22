import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from intersection import *

assert common([1,2,3],[2,3,4]) == [2, 3]
print("intersection: passed")
