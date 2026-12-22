import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from moving_average import *

assert moving_average([1,2,3,4,5],3) == [2.0, 3.0, 4.0]
print("moving average: passed")
