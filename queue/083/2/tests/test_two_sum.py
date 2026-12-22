import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from two_sum import *

assert two_sum([2,7,11,15],9) == (0, 1)
print("two sum: passed")
