import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from binary_search import *

assert search([1,3,5,7,9,11],7) == 3
print("binary search: passed")
