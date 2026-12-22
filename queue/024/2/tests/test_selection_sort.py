import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from selection_sort import *

assert sort([64,25,12,22]) == [12, 22, 25, 64]
print("selection sort: passed")
