import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from mean_median_mode import *

assert summary([2,3,3,5,7]) == (4, 3, 3)
print("mean median mode: passed")
