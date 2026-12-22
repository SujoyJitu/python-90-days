import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from largest_of_three import *

assert largest(3,9,5) == 9
print("largest of three: passed")
