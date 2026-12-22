import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from cubes import *

assert cubes(5) == [1, 8, 27, 64, 125]
print("cubes: passed")
