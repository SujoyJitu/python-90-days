import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from gcd_lcm import *

assert gcd_lcm(12,18) == (6, 36)
print("gcd lcm: passed")
