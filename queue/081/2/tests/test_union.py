import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from union import *

assert union([1,2],[2,3]) == [1, 2, 3]
print("union: passed")
