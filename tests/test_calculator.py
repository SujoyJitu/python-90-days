import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from calculator import *

assert calc(6,3,"/") == 2.0
print("calculator: passed")
