import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from mean_squared_error import *

assert mse([1,2,3],[1,2,5]) == 1.3333333333333333
print("mean squared error: passed")
