import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from linear_search import *

assert search([4,8,15],15) == 2
print("linear search: passed")
