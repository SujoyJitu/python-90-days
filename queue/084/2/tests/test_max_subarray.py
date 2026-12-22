import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from max_subarray import *

assert max_sum([-2,1,-3,4,-1,2,1,-5,4]) == 6
print("max subarray: passed")
