import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from standard_deviation import *

assert std([2,4,4,4,5,5,7,9]) == 2.0
print("standard deviation: passed")
