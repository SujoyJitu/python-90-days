import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from divisors import *

assert divisors(36) == [1, 2, 3, 4, 6, 9, 12, 18, 36]
print("divisors: passed")
