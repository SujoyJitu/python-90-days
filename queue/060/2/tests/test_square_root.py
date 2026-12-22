import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from square_root import *

assert sqrt(49) == 7.0
print("square root: passed")
