import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from smallest_number import *

assert smallest([8,3,9]) == 3
print("smallest number: passed")
