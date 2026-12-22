import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from accuracy_score import *

assert accuracy([1,0,1,1],[1,0,0,1]) == 0.75
print("accuracy score: passed")
