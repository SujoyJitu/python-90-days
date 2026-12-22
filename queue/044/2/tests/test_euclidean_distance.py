import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from euclidean_distance import *

assert distance([0,0],[3,4]) == 5.0
print("euclidean distance: passed")
