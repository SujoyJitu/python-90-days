import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from average import *

assert average([10,20,30]) == 20.0
print("average: passed")
