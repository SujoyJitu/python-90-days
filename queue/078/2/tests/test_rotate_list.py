import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from rotate_list import *

assert rotate([1,2,3,4,5],2) == [4, 5, 1, 2, 3]
print("rotate list: passed")
