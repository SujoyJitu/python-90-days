import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from flatten_list import *

assert flatten([1,[2,[3,4]],5]) == [1, 2, 3, 4, 5]
print("flatten list: passed")
