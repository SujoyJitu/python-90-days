import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from fibonacci import *

assert fib(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
print("fibonacci: passed")
