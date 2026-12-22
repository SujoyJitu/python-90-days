import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from sum_of_list import *

assert total([1,2,3,4]) == 10
print("sum of list: passed")
