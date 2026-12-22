import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from power import *

assert power(2,10) == 1024
print("power: passed")
