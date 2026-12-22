import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from even_odd import *

assert check(7) == 'odd'
print("even odd: passed")
