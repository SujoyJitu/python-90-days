import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from squares import *

assert squares(6) == [1, 4, 9, 16, 25, 36]
print("squares: passed")
