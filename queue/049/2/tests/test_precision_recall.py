import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from precision_recall import *

assert precision_recall([1,0,1,1],[1,1,0,1]) == (0.6666666666666666, 0.6666666666666666)
print("precision recall: passed")
