import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from reverse_number import *

assert reverse_number(12345) == 54321
print("reverse number: passed")
