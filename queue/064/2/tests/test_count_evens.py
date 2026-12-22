import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from count_evens import *

assert count_evens([1,2,3,4,6]) == 3
print("count evens: passed")
