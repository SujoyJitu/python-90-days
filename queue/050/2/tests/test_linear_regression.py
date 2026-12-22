import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from linear_regression import *

assert fit([1,2,3,4],[3,5,7,9]) == (2.0, 1.0)
print("linear regression: passed")
