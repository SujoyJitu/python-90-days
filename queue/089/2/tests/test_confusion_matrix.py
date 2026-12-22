import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from confusion_matrix import *

assert confusion([0,1,1,0],[0,1,0,0]) == [[2, 0], [1, 1]]
print("confusion matrix: passed")
