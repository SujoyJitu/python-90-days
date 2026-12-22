import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from perfect_number import *

assert is_perfect(28) == True
print("perfect number: passed")
