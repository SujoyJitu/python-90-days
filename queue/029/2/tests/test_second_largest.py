import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from second_largest import *

assert second([10,5,20,8]) == 10
print("second largest: passed")
