import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from digit_sum import *

assert digit_sum(9875) == 29
print("digit sum: passed")
