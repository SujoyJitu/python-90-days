import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from linked_list import *

assert list(walk(build([1,2,3]))) == [1, 2, 3]
print("linked list: passed")
