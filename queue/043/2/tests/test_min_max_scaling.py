import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from min_max_scaling import *

assert scale([10,20,30]) == [0.0, 0.5, 1.0]
print("min max scaling: passed")
